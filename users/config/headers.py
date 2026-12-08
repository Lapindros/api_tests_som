class Headers:

    basic = {'Content-Type': 'application/json'}

    @staticmethod
    def authorized(access_token: str) -> dict:
        # accessToken приходит от API уже с префиксом "Bearer "
        return {'Content-Type': 'application/json', 'Authorization': access_token}
