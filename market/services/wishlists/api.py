import allure
import requests
from market.utils.helpers import Helper
from market.config.headers import Headers
from market.services.users.payloads import Payloads
from market.services.users.endpoints import Endpoints
from market.services.users.models.model_user import UserResponse


class WishlistsAPI(Helper):

    def __init__(self):
        self.payloads = Payloads()
        self.headers = Headers()
        self.endpoints = Endpoints()

    @allure.step("Create user")
    def create_user(self) -> UserResponse:
        response = requests.post(
            url=self.endpoints.create_user,
            headers=self.headers.basic,
            json=self.payloads.create_user()
        )
        return self._validate_response(response, UserResponse)

    # @allure.step("Update user")
    # def update_user(self) -> UserResponse:
    #     response = requests.patch(
    #         url=self.endpoints.create_user,
    #         headers=self.headers.basic,
    #         json=self.payloads.create_user()
    #     )
    #     return self.validate_response(response, UserResponse)
