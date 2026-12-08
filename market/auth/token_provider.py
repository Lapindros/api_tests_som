import os


class TokenProvider:

    def get_token_for_role(self, role: str) -> str:
        if role == "admin":
            return self._get_admin_token()
        elif role == "user":
            return self._get_user_token()
        elif role == "premium_user":
            return self._get_premium_user_token()
        else:
            raise ValueError(f"Unsupported role: {role}")

    def _get_admin_token(self) -> str:
        token = os.getenv("API_TOKEN")
        return token

    def _get_user_token(self) -> str:
        return "USER_TOKEN: 123123124124"

    def _get_premium_user_token(self) -> str:
        return "PREMIUM_TOKEN: 123123124124"
