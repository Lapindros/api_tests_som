import allure

from orders.services.orders.api import CreateOrder
from orders.test.assertions import validate_response


@allure.epic('Создание заказа')
class TestCreateOrder:

    # @allure.id()
    @allure.title('Создание заказа через экземпляр класса')
    @allure.description('создаем через класс, проверяем создание')
    def test_create_order(self):
        order_api = CreateOrder()
        order_api.create_order()

    @allure.title('Создание заказа через фикстуру')
    def test_create_order_fixture(self, create_order):
        resp = create_order.create_order()
        validate_response(response=resp)
