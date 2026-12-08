ServiceObjectModel/
├── auth/                       # авторизация: токены и фабрика сервисов под роль
│   ├── role_factory.py
│   └── token_provider.py
├── config/                     # окружение и общие настройки
│   ├── base_test.py            # базовый класс для всех тестов
│   ├── headers.py              # HTTP-заголовки
│   └── stages.py               # URL стендов (dev/release)
├── services/                   # Service Objects — обёртки над API
│   ├── users/
│   │   ├── api.py              # сам сервис (методы create_user и т. п.)
│   │   ├── endpoints.py        # пути эндпоинтов
│   │   ├── payloads.py         # генерация тел запросов
│   │   └── models/
│   │       └── model_user.py   # Pydantic-модели ответа
│   └── wishlists/
│       ├── api.py
│       ├── endpoints.py
│       ├── payloads.py
│       └── models/
│           └── model_wishlist.py
│   ├── card/
│   │   ├── api.py              # сам сервис (методы create_user и т. п.)
│   │   ├── endpoints.py        # пути эндпоинтов
│   │   ├── payloads.py         # генерация тел запросов
│   │   └── models/
│   │
├── tests/                      # сами тесты
│   └── test_example.py
├── utils/
│   ├── helper.py               # validate_response, allure-вложения
│   └── logger.py               # ротируемый логгер
├── conftest.py                 # pytest-фикстуры
├── pytest.ini                  # настройки pytest
└── requirements.txt            # зависимости