import allure

from users.services.users.models.model_user import ErrorResponse, LoginResponse
from users.tests import expected
from users.utils.helpers import validate_response


@allure.epic('Пользователи')
@allure.feature('Авторизация пользователя')
class TestLoginUser:

    @allure.title('Успешная авторизация созданного пользователя')
    def test_login_user_success(self, user_service, created_user):
        response = user_service.login_user(created_user.email, created_user.password)
        body = validate_response(response, LoginResponse, 200)

        assert body.user.email == created_user.email
        assert body.user.name == created_user.name
        assert body.access_token.startswith('Bearer ')
        assert body.refresh_token

    @allure.title('Авторизация с некорректным email возвращает ошибку')
    def test_login_user_with_wrong_email(self, user_service, created_user):
        wrong_email = user_service.payloads.unregistered_email()
        response = user_service.login_user(wrong_email, created_user.password)
        body = validate_response(response, ErrorResponse, 401)

        assert body.message == expected.INCORRECT_CREDENTIALS

    @allure.title('Авторизация с некорректным паролем возвращает ошибку')
    def test_login_user_with_wrong_password(self, user_service, created_user):
        wrong_password = user_service.payloads.wrong_password(created_user.password)
        response = user_service.login_user(created_user.email, wrong_password)
        body = validate_response(response, ErrorResponse, 401)

        assert body.message == expected.INCORRECT_CREDENTIALS
