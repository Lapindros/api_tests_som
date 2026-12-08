import allure
import pytest

from users.services.users.models.model_user import ErrorResponse, RegisterResponse
from users.tests import expected
from users.utils.helpers import validate_response


@allure.epic('Пользователи')
@allure.feature('Регистрация пользователя')
class TestCreateUser:

    @allure.title('Успешная регистрация пользователя с корректными данными')
    def test_create_user_success(self, user_service, user_payload, users_to_delete):
        response = user_service.create_user(user_payload)
        body = validate_response(response, RegisterResponse, 200)
        users_to_delete.append(body.access_token)

        assert body.user.email == user_payload['email']
        assert body.user.name == user_payload['name']
        assert body.access_token.startswith('Bearer ')
        assert body.refresh_token

    @allure.title('Повторная регистрация с уже существующим email возвращает ошибку')
    def test_create_user_with_existing_email(self, user_service, created_user):
        payload = user_service.payloads.create_user(email=created_user.email)
        response = user_service.create_user(payload)
        body = validate_response(response, ErrorResponse, 403)

        assert body.message == expected.USER_ALREADY_EXISTS

    @allure.title('Регистрация без обязательного поля {missing_field} возвращает ошибку')
    @pytest.mark.parametrize('missing_field', expected.REQUIRED_REGISTER_FIELDS)
    def test_create_user_without_required_field(self, user_service, missing_field):
        payload = user_service.payloads.create_user_without(missing_field)
        response = user_service.create_user(payload)
        body = validate_response(response, ErrorResponse, 403)

        assert body.message == expected.REQUIRED_FIELDS_MISSING
