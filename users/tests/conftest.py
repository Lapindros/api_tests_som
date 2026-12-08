from dataclasses import dataclass

import pytest

from users.services.users.api import UserService
from users.services.users.models.model_user import RegisterResponse
from users.utils.helpers import validate_response


@dataclass
class CreatedUser:
    email: str
    password: str
    name: str
    access_token: str


@pytest.fixture
def user_service():
    return UserService()


@pytest.fixture
def user_payload(user_service):
    return user_service.payloads.create_user()


@pytest.fixture
def users_to_delete(user_service):
    """Собирает accessToken созданных в тесте пользователей и удаляет их после теста."""
    tokens: list[str] = []
    yield tokens
    for token in tokens:
        user_service.delete_user(token)


@pytest.fixture
def created_user(user_service, user_payload, users_to_delete) -> CreatedUser:
    response = user_service.create_user(user_payload)
    body = validate_response(response, RegisterResponse, 200)
    users_to_delete.append(body.access_token)
    return CreatedUser(access_token=body.access_token, **user_payload)
