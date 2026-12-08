import os

from market.auth.token_provider import TokenProvider
from market.services.users.api import UsersAPI
from market.services.wishlists.api import WishlistsAPI
from market.config.headers import Headers


class ServiceContainer:
    def __init__(self):
        self.users_api: UsersAPI = None
        self.wishlists_api: WishlistsAPI = None


class MultiRoleServiceFactory:

    def _get_headers_for_role(self, role: str) -> Headers:
        headers = Headers()

        if role == "public":
            headers.basic = {"X-API-KEY": os.getenv("API_TOKEN")}
        elif role == "user":
            token = TokenProvider().get_token_for_role(role)
            headers.basic = {
                "Authorization": f"Bearer {token}",
                "X-User-Role": "user"
            }
        elif role == "admin":
            token = TokenProvider().get_token_for_role(role)
            headers.basic = {
                "Authorization": f"Bearer {token}",
                "X-Task-Id": "api-1",
                "X-Admin-Level": "full"
            }
        else:
            raise ValueError(f"Unknown role: {role}")

        return headers

    def get_services(self, role: str) -> ServiceContainer:
        if role in self._cache:
            return self._cache[role]

        headers = self._get_headers_for_role(role)

        service_apis = {
            "users_api": UsersAPI(),
            "wishlists_api": WishlistsAPI(),
        }

        for api in service_apis.values():
            api.headers = headers

        services = ServiceContainer()
        for name, api in service_apis.items():
            setattr(services, name, api)

        self._cache[role] = services
        return services
