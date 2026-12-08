from typing import TypeVar

import allure
import requests
from pydantic import BaseModel

Model = TypeVar('Model', bound=BaseModel)


@allure.step('Проверка статус-кода {status_code} и валидация ответа моделью')
def validate_response(response: requests.Response, model: type[Model], status_code: int) -> Model:
    assert response.status_code == status_code, \
        f'Ожидался статус {status_code}, получен {response.status_code}: {response.text}'
    return model.model_validate(response.json())
