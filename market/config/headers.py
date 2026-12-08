import os


class Headers:

    # def basic(self):
    #     return {'Content-Type': 'application/json'}

    basic = {
        "Authorization": f"Bearer {os.getenv('API_TOKEN')}",
        "X-Task-Id": "api-3",
        'Content-Type': 'application/json'
    }