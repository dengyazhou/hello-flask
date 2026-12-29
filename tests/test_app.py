"""Tests for the welcome and health endpoints."""

import pytest

from app import WELCOME_MESSAGE, create_app


@pytest.fixture
def client():
    application = create_app()
    application.config.update(TESTING=True)
    return application.test_client()


def test_root_returns_welcome_json(client):
    resp = client.get("/")

    assert resp.status_code == 200
    assert resp.is_json
    assert resp.get_json() == {"message": WELCOME_MESSAGE}


def test_root_rejects_post(client):
    resp = client.post("/")

    assert resp.status_code == 405


def test_health_returns_ok(client):
    resp = client.get("/health")

    assert resp.status_code == 200
    assert resp.is_json
    assert resp.get_json() == {"status": "ok"}


def test_health_is_stable_across_calls(client):
    first = client.get("/health")
    second = client.get("/health")

    assert first.get_json() == second.get_json() == {"status": "ok"}


def test_name_returns_name_json(client):
    resp = client.get("/name")

    assert resp.status_code == 200
    assert resp.is_json
    assert resp.get_json() == {"name": "邓亚州"}


def test_name_rejects_post(client):
    resp = client.post("/name")

    assert resp.status_code == 405
