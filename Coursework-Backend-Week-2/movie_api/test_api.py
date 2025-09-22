import pytest
from flask import json
from datetime import datetime
from api import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_endpoint_index(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json == {"message": "Welcome to the Movie API"}


def test_endpoint_get_movies(client):
    response = client.get("/movies")
    assert response.status_code == 200


def test_endpoint_get_movie(client):
    response = client.get("/movies/1")
    assert response.status_code == 200
