from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

from django.db import close_old_connections, connection
from datetime import timedelta

import pytest
from django.utils import timezone

from alerts.models import AlertSeverity, AlertStatus
from incidents.models import Incident, IncidentSeverity, IncidentStatus
from incidents.services.correlation_service import correlate_alert
from tests.factories.alert_factory import AlertFactory
from tests.factories.log_factory import LogFactory
from tests.factories.service_factory import ServiceFactory


@pytest.mark.django_db
def test_first_alert_creates_incident(alert):
    activity_at = timezone.now()

    incident = correlate_alert(
        alert_id=alert.id,
        activity_at=activity_at,
    )

    assert incident is not None
    assert incident.service_id == alert.service_id
    assert incident.status == IncidentStatus.OPEN
    assert incident.severity == alert.severity
    assert incident.first_occurrence_at == activity_at
    assert incident.last_activity_at == activity_at
    assert alert.__class__.objects.get(pk=alert.pk).incident_id == incident.id


@pytest.mark.django_db
def test_second_alert_within_window_reuses_incident(alert):
    first_activity = timezone.now()

    first_incident = correlate_alert(
        alert_id=alert.id,
        activity_at=first_activity,
    )

    second_alert = AlertFactory(
        service=alert.service,
        log=alert.log,
    )

    second_activity = first_activity + timedelta(minutes=5)

    second_incident = correlate_alert(
        alert_id=second_alert.id,
        activity_at=second_activity,
    )

    assert second_incident.id == first_incident.id
    assert second_incident.last_activity_at == second_activity
    assert second_incident.alerts.count() == 2


@pytest.mark.django_db
def test_alert_from_another_service_creates_separate_incident(
    alert,
    another_user,
):
    activity_at = timezone.now()

    first_incident = correlate_alert(
        alert_id=alert.id,
        activity_at=activity_at,
    )

    another_service = ServiceFactory(created_by=another_user)
    another_log = LogFactory(service=another_service)

    another_alert = AlertFactory(
        service=another_service,
        log=another_log,
    )

    second_incident = correlate_alert(
        alert_id=another_alert.id,
        activity_at=activity_at + timedelta(minutes=2),
    )

    assert first_incident.id != second_incident.id
    assert first_incident.service_id != second_incident.service_id


@pytest.mark.django_db
def test_alert_outside_correlation_window_creates_new_incident(alert):
    first_activity = timezone.now()

    first_incident = correlate_alert(
        alert_id=alert.id,
        activity_at=first_activity,
    )

    second_alert = AlertFactory(
        service=alert.service,
        log=alert.log,
    )

    second_activity = first_activity + timedelta(minutes=11)

    second_incident = correlate_alert(
        alert_id=second_alert.id,
        activity_at=second_activity,
    )

    assert first_incident.id != second_incident.id
    assert second_incident.service_id == first_incident.service_id


@pytest.mark.django_db
def test_higher_severity_alert_escalates_incident(alert):
    activity_at = timezone.now()

    incident = correlate_alert(
        alert_id=alert.id,
        activity_at=activity_at,
    )

    second_alert = AlertFactory(
        service=alert.service,
        log=alert.log,
        severity=AlertSeverity.CRITICAL,
    )

    updated_incident = correlate_alert(
        alert_id=second_alert.id,
        activity_at=activity_at + timedelta(minutes=2),
    )

    assert updated_incident.id == incident.id
    assert updated_incident.severity == IncidentSeverity.CRITICAL


@pytest.mark.django_db
def test_lower_severity_alert_does_not_downgrade_incident(alert):
    alert.severity = AlertSeverity.CRITICAL
    alert.save(update_fields=["severity"])

    activity_at = timezone.now()

    incident = correlate_alert(
        alert_id=alert.id,
        activity_at=activity_at,
    )

    second_alert = AlertFactory(
        service=alert.service,
        log=alert.log,
        severity=AlertSeverity.LOW,
    )

    updated_incident = correlate_alert(
        alert_id=second_alert.id,
        activity_at=activity_at + timedelta(minutes=2),
    )

    assert updated_incident.id == incident.id
    assert updated_incident.severity == IncidentSeverity.CRITICAL


@pytest.mark.django_db
def test_out_of_order_event_preserves_earliest_and_latest_timestamps(alert):
    first_activity = timezone.now()

    incident = correlate_alert(
        alert_id=alert.id,
        activity_at=first_activity,
    )

    older_alert = AlertFactory(
        service=alert.service,
        log=alert.log,
    )

    older_activity = first_activity - timedelta(minutes=5)

    updated_incident = correlate_alert(
        alert_id=older_alert.id,
        activity_at=older_activity,
    )

    assert updated_incident.id == incident.id
    assert updated_incident.first_occurrence_at == older_activity
    assert updated_incident.last_activity_at == first_activity

    newer_alert = AlertFactory(
        service=alert.service,
        log=alert.log,
    )

    newer_activity = first_activity + timedelta(minutes=4)

    updated_incident = correlate_alert(
        alert_id=newer_alert.id,
        activity_at=newer_activity,
    )

    assert updated_incident.first_occurrence_at == older_activity
    assert updated_incident.last_activity_at == newer_activity


@pytest.mark.django_db
def test_already_associated_alert_updates_existing_incident(alert):
    first_activity = timezone.now()

    incident = correlate_alert(
        alert_id=alert.id,
        activity_at=first_activity,
    )

    later_activity = first_activity + timedelta(minutes=3)

    updated_incident = correlate_alert(
        alert_id=alert.id,
        activity_at=later_activity,
    )

    assert updated_incident.id == incident.id
    assert updated_incident.last_activity_at == later_activity
    assert incident.__class__.objects.count() == 1


@pytest.mark.django_db
def test_resolved_alert_is_not_correlated(alert):
    alert.status = AlertStatus.RESOLVED
    alert.save(update_fields=["status"])

    incident = correlate_alert(alert_id=alert.id)

    assert incident is None
    assert alert.__class__.objects.get(pk=alert.pk).incident_id is None
    assert alert.__class__.objects.get(pk=alert.pk).incident_id is None


@pytest.mark.django_db
def test_resolved_incident_is_not_reopened(alert):
    activity_at = timezone.now()

    incident = correlate_alert(
        alert_id=alert.id,
        activity_at=activity_at,
    )

    incident.status = IncidentStatus.RESOLVED
    incident.resolved_at = activity_at
    incident.save(update_fields=["status", "resolved_at"])

    result = correlate_alert(
        alert_id=alert.id,
        activity_at=activity_at + timedelta(minutes=2),
    )

    incident.refresh_from_db()

    assert result.id == incident.id
    assert incident.status == IncidentStatus.RESOLVED
    assert incident.alerts.count() == 1


@pytest.mark.django_db
def test_new_alert_does_not_attach_to_resolved_incident(alert):
    activity_at = timezone.now()

    first_incident = correlate_alert(
        alert_id=alert.id,
        activity_at=activity_at,
    )

    first_incident.status = IncidentStatus.RESOLVED
    first_incident.resolved_at = activity_at
    first_incident.save(update_fields=["status", "resolved_at"])

    second_alert = AlertFactory(
        service=alert.service,
        log=alert.log,
    )

    second_incident = correlate_alert(
        alert_id=second_alert.id,
        activity_at=activity_at + timedelta(minutes=2),
    )

    assert second_incident.id != first_incident.id
    assert second_incident.status == IncidentStatus.OPEN
    assert second_alert.__class__.objects.get(
        pk=second_alert.pk
    ).incident_id == second_incident.id


@pytest.mark.django_db
def test_reprocessing_same_event_is_idempotent(alert):
    activity_at = timezone.now()

    first_result = correlate_alert(
        alert_id=alert.id,
        activity_at=activity_at,
    )

    second_result = correlate_alert(
        alert_id=alert.id,
        activity_at=activity_at,
    )

    first_result.refresh_from_db()

    assert first_result.id == second_result.id
    assert first_result.__class__.objects.count() == 1
    assert first_result.first_occurrence_at == activity_at
    assert first_result.last_activity_at == activity_at



@pytest.mark.django_db
def test_rejects_non_datetime_activity_at(alert):
    from django.core.exceptions import ValidationError

    with pytest.raises(ValidationError, match="valid datetime"):
        correlate_alert(
            alert_id=alert.id,
            activity_at="2026-12-24",
        )


@pytest.mark.django_db
def test_rejects_naive_datetime_activity_at(alert):
    from datetime import datetime

    from django.core.exceptions import ValidationError

    naive_datetime = datetime(2026, 12, 24, 12, 0, 0)

    with pytest.raises(ValidationError, match="timezone-aware"):
        correlate_alert(
            alert_id=alert.id,
            activity_at=naive_datetime,
        )



@pytest.mark.django_db(transaction=True)
def test_concurrent_alerts_for_same_service_create_one_incident(alert):
    if connection.vendor != "postgresql":
        pytest.skip("This concurrency test requires PostgreSQL.")

    second_alert = AlertFactory(
        service=alert.service,
        log=alert.log,
    )

    activity_at = timezone.now()
    barrier = Barrier(2)

    def process_alert(alert_id):
        close_old_connections()

        try:
            # Each worker uses its own PostgreSQL connection.
            with connection.cursor() as cursor:
                cursor.execute("SELECT pg_backend_pid()")
                backend_pid = cursor.fetchone()[0]

            # Start both correlation calls together.
            barrier.wait(timeout=15)

            incident = correlate_alert(
                alert_id=alert_id,
                activity_at=activity_at,
            )

            return incident.id, backend_pid

        finally:
            close_old_connections()

    with ThreadPoolExecutor(max_workers=2) as executor:
        first_future = executor.submit(process_alert, alert.id)
        second_future = executor.submit(process_alert, second_alert.id)

        first_incident_id, first_backend_pid = first_future.result(
            timeout=30
        )
        second_incident_id, second_backend_pid = second_future.result(
            timeout=30
        )

    # Confirm the workers used independent PostgreSQL connections.
    assert first_backend_pid != second_backend_pid

    # Both alerts must belong to the same incident.
    assert first_incident_id == second_incident_id

    # Only one incident should exist for this service.
    assert Incident.objects.filter(
        service=alert.service
    ).count() == 1

    alert.refresh_from_db()
    second_alert.refresh_from_db()

    assert alert.incident_id == second_alert.incident_id
    assert alert.incident_id == first_incident_id