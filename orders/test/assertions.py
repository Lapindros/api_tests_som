import requests
# from pydantic import BaseModel


def validate_response(response: requests.Response, status_code: int = 200,
                      success: bool = True):
    if success:
        assert response.status_code == status_code, response.json()
        # if isinstance(response.json(), dict):
        #     return model(**response.json())
        # elif isinstance(response.json(), list):
        #     return [model(**item) for item in response.json()]
    else:
        assert response.status_code != 200, response.json()
