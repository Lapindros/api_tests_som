from faker import Faker

faker = Faker()


class Payloads:

    def create_user(self, email: str | None = None, password: str | None = None, name: str | None = None) -> dict:
        # Значения генерируются при каждом вызове, чтобы повторные запуски не конфликтовали
        return {
            'email': email or faker.unique.email(),
            'password': password or faker.password(length=12),
            'name': name or faker.first_name(),
        }

    def create_user_without(self, field: str) -> dict:
        payload = self.create_user()
        payload.pop(field)
        return payload

    def login_user(self, email: str, password: str) -> dict:
        return {'email': email, 'password': password}

    def unregistered_email(self) -> str:
        return faker.unique.email()

    def wrong_password(self, password: str) -> str:
        return password + faker.pystr(min_chars=4, max_chars=4)
