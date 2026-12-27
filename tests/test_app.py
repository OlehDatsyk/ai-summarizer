import json

import pytest

from app import create_app
from tests.conftest import responses_body

RESULT = {
    "concise_summary": "Cats sleep a lot.",
    "detailed_summary": "Cats sleep twelve to sixteen hours a day.",
    "bullet_summary": ["Cats sleep", "Mostly by day"],
    "key_takeaways": ["Let them rest"],
}


@pytest.fixture()
def client():
    return create_app().test_client()


@pytest.mark.parametrize("path", ["/", "/static/style.css", "/static/script.js"])
def test_page_and_assets_are_served(client, path):
    assert client.get(path).status_code == 200


def test_health(client):
    assert client.get("/api/health").get_json() == {"status": "ok", "model": "gpt-4o-mini"}


def test_unknown_route_answers_json_404(client):
    response = client.get("/nope")
    assert response.status_code == 404
    assert "error" in response.get_json()


@pytest.mark.parametrize(
    ("payload", "message"),
    [
        ({}, "'text' is required"),
        ({"text": "   "}, "'text' is required"),
        ({"text": "x" * 20001}, "maximum allowed length"),
        ({"text": "Cats", "mode": "haiku"}, "Invalid mode 'haiku'"),
        ({"text": "Cats", "temperature": "warm"}, "must be a number"),
        ({"text": "Cats", "temperature": -1}, "between 0.0 and 2.0"),
    ],
)
def test_summarize_rejects_bad_input(client, payload, message):
    response = client.post("/api/summarize", json=payload)
    assert response.status_code == 400
    assert message in response.get_json()["error"]


def test_summarize_rejects_non_json_body(client):
    response = client.post("/api/summarize", data="cats", content_type="text/plain")
    assert response.status_code == 400


def test_summarize_through_the_sdk(client, openai_http):
    requests, replies = openai_http
    replies["/v1/responses"] = (200, responses_body(json.dumps(RESULT)))
    text = "Cats sleep twelve to sixteen hours a day, mostly during daylight."

    response = client.post("/api/summarize", json={"text": text, "mode": "bullets", "temperature": 0.1})

    assert response.status_code == 200
    body = response.get_json()
    assert body["bullet_summary"] == ["Cats sleep", "Mostly by day"]
    assert body["mode"] == "bullets"
    assert body["word_count"] == 11
    sent = requests[0]
    assert sent["model"] == "gpt-4o-mini"
    assert sent["temperature"] == 0.1
    assert sent["text"]["format"]["type"] == "json_schema"
    assert sent["text"]["format"]["strict"] is True
    assert text in sent["input"][1]["content"]
    assert "bullet_summary" in sent["input"][1]["content"]


def test_summarize_reports_api_errors_as_502(client, openai_http):
    _, replies = openai_http
    replies["/v1/responses"] = (400, {"error": {"message": "context too long", "type": "invalid_request_error"}})

    response = client.post("/api/summarize", json={"text": "Cats"})

    assert response.status_code == 502
    assert "context too long" in response.get_json()["error"]


@pytest.mark.parametrize(
    ("output", "message"),
    [("not json", "malformed JSON"), (json.dumps({"concise_summary": "x"}), "missing required fields")],
)
def test_summarize_reports_bad_model_output_as_502(client, openai_http, output, message):
    _, replies = openai_http
    replies["/v1/responses"] = (200, responses_body(output))

    response = client.post("/api/summarize", json={"text": "Cats"})

    assert response.status_code == 502
    assert message in response.get_json()["error"]
