
from datetime import datetime, timedelta

from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils import timezone

from alerts.models import Alert, AlertStatus
from incidents.models import (
    Incident,
    IncidentSeverity,
    IncidentStatus,
)
from monitoring.models import Service


# ---------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------

CORRELATION_WINDOW = timedelta(minutes=10)

ACTIVE_INCIDENT_STATUSES = (
    IncidentStatus.OPEN,
    IncidentStatus.ACKNOWLEDGED,
    IncidentStatus.INVESTIGATING,
)


# Higher number means higher severity.
SEVERITY_RANK = {
    IncidentSeverity.LOW: 1,
    IncidentSeverity.MEDIUM: 2,
    IncidentSeverity.HIGH: 3,
    IncidentSeverity.CRITICAL: 4,
}


# ---------------------------------------------------------------------
# Severity handling
# ---------------------------------------------------------------------

def _get_highest_severity(current_severity, incoming_severity):
    """
    Return the higher of the existing incident severity
    and the incoming alert severity.

    Incident severity can increase, but never decrease.
    """

    current_rank = SEVERITY_RANK.get(current_severity, 0)
    incoming_rank = SEVERITY_RANK.get(incoming_severity, 0)

    if incoming_rank > current_rank:
        return incoming_severity

    return current_severity


# ---------------------------------------------------------------------
# Incident update
# ---------------------------------------------------------------------

def _update_incident(incident, alert, activity_at):
    """
    Update an existing active incident.

    Responsibilities:
    - Increase severity when necessary.
    - Preserve the earliest event timestamp.
    - Preserve the latest event timestamp.
    - Never reopen a resolved incident.
    - Never downgrade severity.
    """

    if incident.status == IncidentStatus.RESOLVED:
        return incident

    updated_fields = []

    # Severity must never decrease.
    highest_severity = _get_highest_severity(
        incident.severity,
        alert.severity,
    )

    if highest_severity != incident.severity:
        incident.severity = highest_severity
        updated_fields.append("severity")

    # Preserve the earliest event timestamp.
    if activity_at < incident.first_occurrence_at:
        incident.first_occurrence_at = activity_at
        updated_fields.append("first_occurrence_at")

    # Preserve the latest event timestamp.
    if activity_at > incident.last_activity_at:
        incident.last_activity_at = activity_at
        updated_fields.append("last_activity_at")

    if updated_fields:
        updated_fields.append("updated_at")

        incident.save(update_fields=updated_fields)

    return incident


# ---------------------------------------------------------------------
# Incident creation
# ---------------------------------------------------------------------

def _create_incident(alert, activity_at):
    """
    Create a new incident using the incoming alert.

    The caller must already have:
    - Started a database transaction.
    - Locked the Service row.
    - Checked for an eligible existing incident.
    """

    return Incident.objects.create(
        service_id=alert.service_id,
        title=alert.message[:255],
        description=alert.message,
        status=IncidentStatus.OPEN,
        severity=alert.severity,
        first_occurrence_at=activity_at,
        last_activity_at=activity_at,
    )


# ---------------------------------------------------------------------
# Find an eligible incident
# ---------------------------------------------------------------------

def _find_candidate_incident(service_id, activity_at):
    """
    Find and lock the most recently active eligible incident
    for the given service.

    The correlation window is symmetric around activity_at.
    This supports out-of-order event delivery.

    The caller must already hold the Service row lock.
    """

    window_start = activity_at - CORRELATION_WINDOW
    window_end = activity_at + CORRELATION_WINDOW

    return (
        Incident.objects
        .select_for_update()
        .filter(
            service_id=service_id,
            status__in=ACTIVE_INCIDENT_STATUSES,
            last_activity_at__gte=window_start,
            last_activity_at__lte=window_end,
        )
        .order_by(
            "-last_activity_at",
            "-created_at",
        )
        .first()
    )


# ---------------------------------------------------------------------
# Main correlation entry point
# ---------------------------------------------------------------------

def correlate_alert(alert_id, activity_at=None):
    """
    Correlate an alert with an incident.

    Parameters:
        alert_id:
            Primary key of the alert to correlate.

        activity_at:
            Timestamp of the event that triggered the alert.

            Automated log processing should pass log.created_at.

            Manual API alert creation can omit this argument,
            in which case the current server timestamp is used.

    Returns:
        Incident:
            The associated or newly created incident.

        None:
            If the alert does not exist, its service no longer
            exists, or the alert is resolved.

    Lock order:
        Service -> Incident -> Alert

    Important:
        Correlation operations serialize on the Service row.
        Incident resolution and other operations that modify
        incident state must follow the same locking convention.
    """

    # -------------------------------------------------------------
    # 1. Fetch the initial alert to identify its Service
    # -------------------------------------------------------------

    try:
        initial_alert = (
            Alert.objects
            .only(
                "id",
                "service_id",
            )
            .get(pk=alert_id)
        )

    except Alert.DoesNotExist:
        return None

    if activity_at is None:
        activity_at = timezone.now()

    if not isinstance(activity_at, datetime):
        raise ValidationError(
            "activity_at must be a valid datetime."
        )

    if timezone.is_naive(activity_at):
        raise ValidationError(
            "activity_at must be timezone-aware."
        )

    # -------------------------------------------------------------
    # 2. Start transaction and lock the Service row
    # -------------------------------------------------------------

    with transaction.atomic():

        try:
            Service.objects.select_for_update().get(
                pk=initial_alert.service_id
            )

        except Service.DoesNotExist:
            return None

        # ---------------------------------------------------------
        # 3. Re-fetch the authoritative Alert state
        # ---------------------------------------------------------

        try:
            current_alert = (
                Alert.objects
                .only(
                    "id",
                    "service_id",
                    "incident_id",
                    "status",
                )
                .get(pk=alert_id)
            )

        except Alert.DoesNotExist:
            return None

        # Resolved alerts must not participate in correlation.
        if current_alert.status == AlertStatus.RESOLVED:
            return None

        # The alert must still belong to the Service we locked.
        if current_alert.service_id != initial_alert.service_id:
            return None

        # ---------------------------------------------------------
        # 4. Lock an already-associated Incident
        # ---------------------------------------------------------

        existing_incident = None

        if current_alert.incident_id is not None:

            existing_incident = (
                Incident.objects
                .select_for_update()
                .filter(
                    pk=current_alert.incident_id,
                )
                .first()
            )

            # An association to an incident belonging to another
            # service indicates a data-integrity problem.
            if (
                existing_incident is not None
                and existing_incident.service_id
                != current_alert.service_id
            ):
                raise ValidationError(
                    "Alert and Incident must belong to the same Service."
                )

        # ---------------------------------------------------------
        # 5. Find a candidate Incident if the alert is unassociated
        # ---------------------------------------------------------

        candidate_incident = None

        if current_alert.incident_id is None:

            candidate_incident = _find_candidate_incident(
                service_id=current_alert.service_id,
                activity_at=activity_at,
            )

        # ---------------------------------------------------------
        # 6. Lock the authoritative Alert row
        # ---------------------------------------------------------

        try:
            alert = (
                Alert.objects
                .select_for_update()
                .get(pk=alert_id)
            )

        except Alert.DoesNotExist:
            return None

        # Verify that the alert still belongs to the locked Service.
        if alert.service_id != initial_alert.service_id:
            return None

        # The alert may have been resolved while waiting for locks.
        if alert.status == AlertStatus.RESOLVED:
            return None

        # ---------------------------------------------------------
        # 7. Handle an existing association
        # ---------------------------------------------------------

        if alert.incident_id is not None:

            # Never silently reassign an alert.
            if (
                existing_incident is None
                or alert.incident_id != existing_incident.pk
            ):

                # If the previous incident was deleted, its SET_NULL
                # relationship may have changed while we were waiting.
                # Do not guess or silently create a new association.
                raise ValidationError(
                    "Alert incident association changed unexpectedly."
                )

            # Never reopen or modify a resolved incident.
            if existing_incident.status == IncidentStatus.RESOLVED:
                return existing_incident

            # Repeated processing updates the existing incident
            # without creating another incident.
            return _update_incident(
                incident=existing_incident,
                alert=alert,
                activity_at=activity_at,
            )

        # ---------------------------------------------------------
        # 8. Reuse the candidate or create a new Incident
        # ---------------------------------------------------------

        incident = candidate_incident

        # Recheck candidate eligibility while its row is locked.
        if incident is not None:

            if (
                incident.status not in ACTIVE_INCIDENT_STATUSES
                or incident.service_id != alert.service_id
                or not (
                    activity_at - CORRELATION_WINDOW
                    <= incident.last_activity_at
                    <= activity_at + CORRELATION_WINDOW
                )
            ):
                incident = None

        if incident is None:

            incident = _create_incident(
                alert=alert,
                activity_at=activity_at,
            )

        # ---------------------------------------------------------
        # 9. Associate the Alert with the Incident
        # ---------------------------------------------------------

        alert.incident = incident

        alert.save(
            update_fields=["incident"]
        )

        # ---------------------------------------------------------
        # 10. Update Incident severity and activity
        # ---------------------------------------------------------

        incident = _update_incident(
            incident=incident,
            alert=alert,
            activity_at=activity_at,
        )

        return incident
