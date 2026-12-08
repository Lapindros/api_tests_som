import pytest
from market.auth.role_factory import MultiRoleServiceFactory


@pytest.fixture(scope="session")
def get_service_by_role():
    factory = MultiRoleServiceFactory()
    return factory.get_services
