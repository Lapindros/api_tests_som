import pytest

from orders.services.orders.api import CreateOrder


@pytest.fixture
def create_order():
    return CreateOrder()
