
import pytest

from django.test import Client
from rest_framework.test import APIClient

from tests.factories import (
    UserFactory,
    ServiceFactory,
    LogFactory,
    AlertFactory,
)


@pytest.fixture
def user(db):
    return UserFactory()


@pytest.fixture
def another_user(db):
    return UserFactory()


@pytest.fixture
def service(db, user):
    return ServiceFactory(created_by=user)


@pytest.fixture
def log(db, service):
    return LogFactory(service=service)


@pytest.fixture
def alert(db, service, log):
    return AlertFactory(service=service, log=log)


@pytest.fixture
def client():
    return Client()


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def authenticated_user(user):
    return user


@pytest.fixture
def authenticated_api_client(user):
    client = APIClient()
    client.force_authenticate(user=user)
    return client
