import pytest


class BaseTest:

    _service_by_role = None

    @property
    def admin(self):
        return self._service_by_role("admin")

    @property
    def manager(self):
        return self._service_by_role("manager")

    @property
    def public(self):
        return self._service_by_role("public")

    @pytest.fixture(autouse=True)
    def _inject_services(self, get_service_by_role):
        self._service_by_role = get_service_by_role
