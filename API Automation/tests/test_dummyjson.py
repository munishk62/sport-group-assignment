import pytest

@pytest.mark.parametrize("endpoint, expected_keys", [
    ("products", ["products", "total", "skip", "limit"]),
    ("users", ["users", "total", "skip", "limit"]),
    ("posts", ["posts", "total", "skip", "limit"]),
    ("quotes", ["quotes", "total", "skip", "limit"]),
])
def test_dummyjson_list_endpoints(dummyjson_client, endpoint, expected_keys):
    resp = dummyjson_client.get(endpoint)
    assert resp.status_code == 200
    data = resp.json()
    for key in expected_keys:
        assert key in data, f"Key '{key}' missing in response for /{endpoint}"
    # Validate that items are a list and not empty
    first_list_key = expected_keys[0]  # e.g. "products"
    assert isinstance(data[first_list_key], list), f"{first_list_key} should be a list"
    assert len(data[first_list_key]) > 0

def test_dummyjson_get_product_by_id(dummyjson_client):
    product_id = 1
    resp = dummyjson_client.get(f"products/{product_id}")
    assert resp.status_code == 200
    data = resp.json()
    # Validate some fields exist
    for field in ["id", "title", "price", "description", "category", "thumbnail"]:
        assert field in data, f"Field '{field}' missing in product/{product_id}"
    assert data["id"] == product_id

@pytest.mark.parametrize("new_post", [
    {"title": "foo", "body": "bar", "userId": 5},
    {"title": "", "body": "", "userId": None},
])
def test_dummyjson_create_post(dummyjson_client, new_post):
    resp = dummyjson_client.post("posts/add", json=new_post)
    assert resp.status_code in (200, 201), "Create post should respond with 200 or 201"
    data = resp.json()
    # Validate the response mirrors the input plus an id
    assert "id" in data
    # Optional: if input values are non‑empty, verify they match
    if new_post["title"]:
        assert data["title"] == new_post["title"]
    if new_post["body"]:
        assert data["body"] == new_post["body"]

def test_dummyjson_not_found(dummyjson_client):
    # Very high ID to likely not exist
    resp = dummyjson_client.get("products/999999")
    # Depending on API behavior this might be 404 or empty
    assert resp.status_code == 404 or resp.status_code == 200
    # If 200, likely body will indicate no product
    if resp.status_code == 200:
        data = resp.json()
        assert "product" in data or data == {}, "Unexpected structure for non-existing product"
