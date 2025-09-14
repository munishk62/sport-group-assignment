import pytest

@pytest.mark.parametrize("post_id, expected_user_id", [
    (1, 1),
    (50, 5),
    (100, 10),
])
def test_jsonplaceholder_get_post_by_id(placeholder_client, post_id, expected_user_id):
    resp = placeholder_client.get(f"posts/{post_id}")
    assert resp.status_code == 200
    data = resp.json()
    assert data["id"] == post_id
    assert data["userId"] == expected_user_id

def test_jsonplaceholder_get_comments_for_post(placeholder_client):
    post_id = 1
    resp = placeholder_client.get(f"posts/{post_id}/comments")
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, list)
    assert len(data) > 0
    # Validate comment schema
    sample = data[0]
    for field in ["postId", "id", "name", "email", "body"]:
        assert field in sample

def test_jsonplaceholder_create_post(placeholder_client):
    new_post = {"title": "test title", "body": "test body", "userId": 1}
    resp = placeholder_client.post("posts", json=new_post)
    assert resp.status_code in (200, 201)
    data = resp.json()
    assert "id" in data
    assert data["title"] == new_post["title"]
    assert data["body"] == new_post["body"]

def test_jsonplaceholder_delete_post(placeholder_client):
    post_id = 1
    resp = placeholder_client.delete(f"posts/{post_id}")
    # According to JSONPlaceholder docs, deleting returns an empty object
    assert resp.status_code == 200 or resp.status_code == 204
    # If returns body, validate it’s empty
    if resp.text:
        assert resp.json() == {}
