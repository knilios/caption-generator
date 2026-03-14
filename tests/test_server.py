from io import BytesIO

import pytest

from server import app


@pytest.fixture()
def client():
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client


def test_index_page_loads(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Image Caption Generator" in response.data


def test_submit_without_image_returns_error(client):
    response = client.post("/submit", data={}, content_type="multipart/form-data")

    assert response.status_code == 200
    assert b"No image file was uploaded." in response.data


def test_submit_with_image_shows_generated_caption(client, monkeypatch):
    monkeypatch.setattr("server.save_image", lambda image: "static/test.jpg")
    monkeypatch.setattr("server.generate_caption", lambda image_path: "a small cat on a sofa")

    data = {
        "image": (BytesIO(b"fake-image-bytes"), "test.jpg"),
    }

    response = client.post("/submit", data=data, content_type="multipart/form-data")

    assert response.status_code == 200
    assert b"a small cat on a sofa" in response.data
    assert b"/static/test.jpg" in response.data
