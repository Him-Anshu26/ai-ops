
from django.db import models
from django.utils import timezone


class IncidentStatus(models.TextChoices):
    OPEN = 'open', 'Open'
    ACKNOWLEDGED = 'acknowledged', 'Acknowledged'
    INVESTIGATING = 'investigating', 'Investigating'
    RESOLVED = 'resolved', 'Resolved'


class IncidentSeverity(models.TextChoices):
    LOW = 'low', 'Low'
    MEDIUM = 'medium', 'Medium'
    HIGH = 'high', 'High'
    CRITICAL = 'critical', 'Critical'


class Incident(models.Model):
    service = models.ForeignKey(
        'monitoring.Service',
        on_delete=models.CASCADE,
        related_name='incidents',
    )

    title = models.CharField(max_length=255)

    description = models.TextField(blank=True)

    status = models.CharField(
        max_length=15,
        choices=IncidentStatus.choices,
        default=IncidentStatus.OPEN,
    )

    severity = models.CharField(
        max_length=8,
        choices=IncidentSeverity.choices,
        default=IncidentSeverity.MEDIUM,
    )

    first_occurrence_at = models.DateTimeField(
        default=timezone.now,
    )

    last_activity_at = models.DateTimeField(
        default=timezone.now,
    )

    resolved_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-last_activity_at']

        indexes = [
            models.Index(
                fields=['service', 'status'],
                name='idx_inc_service_status',
            ),
            models.Index(
                fields=['service', '-last_activity_at'],
                name='idx_inc_service_activity',
            ),
        ]

    def __str__(self):
        return (
            f"{self.title} - "
            f"{self.service.name} ({self.status})"
        )
