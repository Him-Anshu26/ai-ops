
import pytest
from types import SimpleNamespace
from rest_framework.exceptions import ErrorDetail

from alerts.models import (
    AlertStatus,
    AlertSeverity,
    AlertType,
)

from alerts.serializers.alert_serializer import (
    AlertWriteSerializer,
    AlertReadSerializer,
    AlertResolveSerializer,
)

from tests.factories import AlertFactory, ServiceFactory, UserFactory


@pytest.mark.django_db
class TestAlertWriteSerializer:

    # ---------------------------------------------------------
    # Valid Data
    # ---------------------------------------------------------

    @pytest.fixture
    def request_context(self, user):
        request = SimpleNamespace(user=user)
        return {"request": request}

    def test_valid_alert_creation(self, service, request_context):
        serializer = AlertWriteSerializer(
            data={
                "service": service.id,
                "alert_type": AlertType.ERROR,
                "alert_key": "error:500",
                "severity": AlertSeverity.HIGH,
                "status": AlertStatus.OPEN,
                "message": "Server error",
            },
            context=request_context,
        )

        assert serializer.is_valid(), serializer.errors


    # ---------------------------------------------------------
    # Severity Validation
    # ---------------------------------------------------------

    def test_invalid_severity_fails(self, service, request_context):
        serializer = AlertWriteSerializer(
            data={
                "service": service.id,
                "alert_type": AlertType.ERROR,
                "alert_key": "error:500",
                "severity": "invalid",
                "status": AlertStatus.OPEN,
            },
            context=request_context,
        )

        assert not serializer.is_valid()
        assert serializer.errors["severity"][0] == ErrorDetail(
            '"invalid" is not a valid choice.',
            code="invalid_choice",
        )


    # ---------------------------------------------------------
    # Status Validation
    # ---------------------------------------------------------

    def test_invalid_status_fails(self, service, request_context):
        serializer = AlertWriteSerializer(
            data={
                "service": service.id,
                "alert_type": AlertType.ERROR,
                "alert_key": "error:500",
                "status": "invalid",
            },
            context=request_context,
        )

        assert not serializer.is_valid()
        assert serializer.errors["status"][0] == ErrorDetail(
            '"invalid" is not a valid choice.',
            code="invalid_choice",
        )


    # ---------------------------------------------------------
    # Alert Type Validation
    # ---------------------------------------------------------

    def test_invalid_alert_type_fails(self, service, request_context):
        serializer = AlertWriteSerializer(
            data={
                "service": service.id,
                "alert_type": "invalid",
                "alert_key": "error:500",
            },
            context=request_context,
        )

        assert not serializer.is_valid()
        assert serializer.errors["alert_type"][0] == ErrorDetail(
            '"invalid" is not a valid choice.',
            code="invalid_choice",
        )


    # ---------------------------------------------------------
    # Alert Key Validation
    # ---------------------------------------------------------

    def test_alert_key_is_trimmed(self, service, request_context):
        serializer = AlertWriteSerializer(
            data={
                "service": service.id,
                "alert_type": AlertType.ERROR,
                "alert_key": "  error:500  ",
            },
            context=request_context,
        )

        assert serializer.is_valid(), serializer.errors
        assert serializer.validated_data["alert_key"] == "error:500"


    def test_empty_alert_key_fails(self, service, request_context):
        serializer = AlertWriteSerializer(
            data={
                "service": service.id,
                "alert_type": AlertType.ERROR,
                "alert_key": "",
            },
            context=request_context,
        )

        assert not serializer.is_valid()
        assert serializer.errors["alert_key"][0] == ErrorDetail(
            "This field may not be blank.",
            code="blank",
        )


    def test_invalid_alert_key_format_fails(self, service, request_context):
        serializer = AlertWriteSerializer(
            data={
                "service": service.id,
                "alert_type": AlertType.ERROR,
                "alert_key": "server-error",
            },
            context=request_context,
        )

        assert not serializer.is_valid()
        assert serializer.errors["alert_key"][0] == ErrorDetail(
            "Alert key format must be '<type>:<id>'.",
            code="invalid",
        )


    # ---------------------------------------------------------
    # Optional Message
    # ---------------------------------------------------------

    def test_message_can_be_blank(self, service, request_context):
        serializer = AlertWriteSerializer(
            data={
                "service": service.id,
                "alert_type": AlertType.ERROR,
                "alert_key": "error:500",
                "message": "",
            },
            context=request_context,
        )

        assert serializer.is_valid(), serializer.errors


@pytest.mark.django_db
class TestAlertWriteSerializerOwnership:
    """
    Tests ownership enforcement in AlertWriteSerializer.

    Covers:
    - Owner accessing their own service
    - Normal user accessing another user's service
    - Staff non-superuser accessing another user's service
    - Superuser accessing another user's service
    - Missing request context
    - Unauthenticated request context
    """

    def test_owner_can_use_own_service(self):
        user = UserFactory()
        service = ServiceFactory(created_by=user)

        request = SimpleNamespace(user=user)

        serializer = AlertWriteSerializer(
            data={
                "service": service.id,
                "alert_type": AlertType.ERROR,
                "alert_key": "error:500",
                "severity": AlertSeverity.HIGH,
                "status": AlertStatus.OPEN,
                "message": "Owner service access",
            },
            context={"request": request},
        )

        assert serializer.is_valid(), serializer.errors
        assert serializer.validated_data["service"] == service

    def test_normal_user_cannot_use_another_users_service(self):
        user = UserFactory()
        another_user = UserFactory()

        foreign_service = ServiceFactory(created_by=another_user)

        request = SimpleNamespace(user=user)

        serializer = AlertWriteSerializer(
            data={
                "service": foreign_service.id,
                "alert_type": AlertType.ERROR,
                "alert_key": "error:500",
                "severity": AlertSeverity.HIGH,
                "status": AlertStatus.OPEN,
                "message": "Foreign service access",
            },
            context={"request": request},
        )

        assert not serializer.is_valid()
        assert "service" in serializer.errors
        assert "Invalid service." in str(serializer.errors["service"])

    def test_staff_non_superuser_cannot_use_another_users_service(self):
        staff_user = UserFactory(
            is_staff=True,
            is_superuser=False,
        )
        another_user = UserFactory()

        foreign_service = ServiceFactory(created_by=another_user)

        request = SimpleNamespace(user=staff_user)

        serializer = AlertWriteSerializer(
            data={
                "service": foreign_service.id,
                "alert_type": AlertType.ERROR,
                "alert_key": "error:500",
                "severity": AlertSeverity.HIGH,
                "status": AlertStatus.OPEN,
                "message": "Staff foreign service access",
            },
            context={"request": request},
        )

        assert not serializer.is_valid()
        assert "service" in serializer.errors
        assert "Invalid service." in str(serializer.errors["service"])

    def test_superuser_can_use_another_users_service(self):
        superuser = UserFactory(is_superuser=True)
        another_user = UserFactory()

        foreign_service = ServiceFactory(created_by=another_user)

        request = SimpleNamespace(user=superuser)

        serializer = AlertWriteSerializer(
            data={
                "service": foreign_service.id,
                "alert_type": AlertType.ERROR,
                "alert_key": "error:500",
                "severity": AlertSeverity.HIGH,
                "status": AlertStatus.OPEN,
                "message": "Superuser foreign service access",
            },
            context={"request": request},
        )

        assert serializer.is_valid(), serializer.errors
        assert serializer.validated_data["service"] == foreign_service

    def test_missing_request_context_is_rejected(self):
        user = UserFactory()
        service = ServiceFactory(created_by=user)

        serializer = AlertWriteSerializer(
            data={
                "service": service.id,
                "alert_type": AlertType.ERROR,
                "alert_key": "error:500",
                "severity": AlertSeverity.HIGH,
                "status": AlertStatus.OPEN,
                "message": "Missing request context",
            },
        )

        assert not serializer.is_valid()
        assert "service" in serializer.errors
        assert (
            "Authenticated request context is required."
            in str(serializer.errors["service"])
        )

    def test_unauthenticated_request_context_is_rejected(self):
        user = SimpleNamespace(
            is_authenticated=False,
            is_superuser=False,
        )

        request = SimpleNamespace(user=user)

        service_owner = UserFactory()
        service = ServiceFactory(created_by=service_owner)

        serializer = AlertWriteSerializer(
            data={
                "service": service.id,
                "alert_type": AlertType.ERROR,
                "alert_key": "error:500",
                "severity": AlertSeverity.HIGH,
                "status": AlertStatus.OPEN,
                "message": "Unauthenticated request",
            },
            context={"request": request},
        )

        assert not serializer.is_valid()
        assert "service" in serializer.errors
        assert (
            "Authenticated request context is required."
            in str(serializer.errors["service"])
        )


@pytest.mark.django_db
class TestAlertReadSerializer:

    def test_read_serializer_returns_expected_fields(self):
        alert = AlertFactory()
        serializer = AlertReadSerializer(alert)
        data = serializer.data

        assert data["id"] == alert.id
        assert data["service"] == alert.service.id
        assert data["service_name"] == alert.service.name
        assert data["message"] == alert.message

    def test_read_serializer_contains_read_only_fields(self):
        alert = AlertFactory()
        serializer = AlertReadSerializer(alert)

        assert "created_at" in serializer.data
        assert "last_triggered_at" in serializer.data



class TestAlertResolveSerializer:

    def test_resolving_alert_requires_note(self):
        serializer = AlertResolveSerializer(
            data={
                "status": AlertStatus.RESOLVED,
                "resolution_note": "",
            }
        )

        assert not serializer.is_valid()
        assert serializer.errors["resolution_note"][0] == ErrorDetail(
            "Resolution note is required.",
            code="invalid",
        )

    def test_resolving_alert_with_note_is_valid(self):
        serializer = AlertResolveSerializer(
            data={
                "status": AlertStatus.RESOLVED,
                "resolution_note": "Fixed database issue",
            }
        )

        assert serializer.is_valid(), serializer.errors

    def test_open_status_without_note_is_valid(self):
        serializer = AlertResolveSerializer(
            data={
                "status": AlertStatus.OPEN,
            }
        )

        assert serializer.is_valid(), serializer.errors
