import pytest
from utils.api_client import APIClient

@pytest.fixture
def dummyjson_client():
    return APIClient("https://dummyjson.com")

@pytest.fixture
def placeholder_client():
    return APIClient("https://jsonplaceholder.typicode.com")
