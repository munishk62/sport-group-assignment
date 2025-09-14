import requests

class APIClient:
    def __init__(self, base_url):
        self.base_url = base_url.rstrip('/')

    def get(self, endpoint, params=None):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        return requests.get(url, params=params)

    def post(self, endpoint, json=None):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        return requests.post(url, json=json)

    def put(self, endpoint, json=None):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        return requests.put(url, json=json)

    def patch(self, endpoint, json=None):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        return requests.patch(url, json=json)

    def delete(self, endpoint):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        return requests.delete(url)
