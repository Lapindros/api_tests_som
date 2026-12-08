import time

import allure
import requests

from allure_resp import attach_request_data
from users.config.headers import Headers
from users.services.users.endpoints import Endpoints
from users.services.users.payloads import Payloads


class UserService:

    def __init__(self):
        self.payloads = Payloads()
        self.headers = Headers()
        self.endpoints = Endpoints()

    def _send(self, method: str, url: str, **kwargs) -> requests.Response:
        request_time = time.time()
        response = requests.request(method, url, **kwargs)
        response_time = time.time()
        attach_request_data(response, request_time, response_time)
        return response

    @allure.step('Регистрация пользователя')
    def create_user(self, payload: dict) -> requests.Response:
        return self._send('POST', self.endpoints.register, headers=self.headers.basic, json=payload)

    @allure.step('Авторизация пользователя')
    def login_user(self, email: str, password: str) -> requests.Response:
        return self._send('POST', self.endpoints.login, headers=self.headers.basic,
                          json=self.payloads.login_user(email, password))

    @allure.step('Удаление пользователя')
    def delete_user(self, access_token: str) -> requests.Response:
        return self._send('DELETE', self.endpoints.user, headers=self.headers.authorized(access_token))
