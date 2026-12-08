import time

import allure
import requests

from orders.services.orders.endpoints import Endpoints
from orders.services.orders.payloads import Payloads
from allure_resp import attach_request_data

from orders.utils.logger import logger


class CreateOrder:

    def __init__(self):
        self.payloads = Payloads()
        # self.headers = Headers()
        self.endpoints = Endpoints()

    @allure.step('Создание заказа')
    def create_order(self):
        request_time = time.time()
        logger.info(f'Отправка запроса на эндпоинт {self.endpoints.create_order}')
        logger.info(f"время отправки запроса {request_time}")

        response = requests.post(
            url=self.endpoints.create_order,
            headers={'Content-Type': 'application/json'},
            json=self.payloads.create_order()
        )
        logger.debug(f"ответ {response.status_code}, {response.json()}")
        response_time = time.time()
        logger.info(f"время получения ответа {response_time}")

        attach_request_data(response, request_time, response_time)
        return response
