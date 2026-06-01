"""
Автотесты для сервиса PostmanEcho (https://postman-echo.com)
Проверяют поведение GET и POST эндпоинтов.
"""

import pytest
import requests

BASE_URL = "https://postman-echo.com"


class TestGetRequests:
    """Тесты для GET-запросов к /get"""

    def test_get_status_code(self):
        """GET /get должен возвращать статус 200"""
        response = requests.get(f"{BASE_URL}/get")
        assert response.status_code == 200

    def test_get_response_is_json(self):
        """GET /get должен возвращать валидный JSON"""
        response = requests.get(f"{BASE_URL}/get")
        data = response.json()
        assert isinstance(data, dict)

    def test_get_with_query_params(self):
        """GET /get должен возвращать переданные query-параметры"""
        params = {"foo": "bar", "num": "42"}
        response = requests.get(f"{BASE_URL}/get", params=params)
        assert response.status_code == 200

        data = response.json()
        # Сервер возвращает переданные параметры в поле "args"
        assert data["args"]["foo"] == "bar"
        assert data["args"]["num"] == "42"

    def test_get_url_field_in_response(self):
        """GET /get должен возвращать запрошенный URL в теле ответа"""
        response = requests.get(f"{BASE_URL}/get")
        data = response.json()
        # Поле "url" содержит адрес запроса
        assert "url" in data
        assert "postman-echo.com/get" in data["url"]

    def test_get_headers_reflected(self):
        """GET /get должен отражать заголовки запроса"""
        custom_headers = {"X-Custom-Header": "hello-test"}
        response = requests.get(f"{BASE_URL}/get", headers=custom_headers)
        assert response.status_code == 200

        data = response.json()
        # Сервер возвращает заголовки в поле "headers"
        assert "headers" in data
        assert data["headers"].get("x-custom-header") == "hello-test"


class TestPostRequests:
    """Тесты для POST-запросов к /post"""

    def test_post_status_code(self):
        """POST /post должен возвращать статус 200"""
        response = requests.post(f"{BASE_URL}/post")
        assert response.status_code == 200

    def test_post_with_json_body(self):
        """POST /post должен возвращать переданное JSON-тело в поле 'json'"""
        payload = {"name": "Alice", "age": 30}
        response = requests.post(f"{BASE_URL}/post", json=payload)
        assert response.status_code == 200

        data = response.json()
        assert data["json"]["name"] == "Alice"
        assert data["json"]["age"] == 30

    def test_post_with_form_data(self):
        """POST /post с form-data должен вернуть данные в поле 'form'"""
        form_data = {"username": "testuser", "password": "secret"}
        response = requests.post(f"{BASE_URL}/post", data=form_data)
        assert response.status_code == 200

        data = response.json()
        # Form-данные приходят в поле "form"
        assert data["form"]["username"] == "testuser"
        assert data["form"]["password"] == "secret"

    def test_post_content_type_json(self):
        """POST /post с JSON должен принять правильный Content-Type"""
        response = requests.post(f"{BASE_URL}/post", json={"key": "value"})
        assert response.status_code == 200

        data = response.json()
        # Сервер отражает заголовки — убеждаемся, что content-type был application/json
        content_type = data["headers"].get("content-type", "")
        assert "application/json" in content_type

    def test_post_with_query_params_and_body(self):
        """POST /post может одновременно принимать query-параметры и тело"""
        params = {"source": "pytest"}
        payload = {"message": "hello"}
        response = requests.post(f"{BASE_URL}/post", params=params, json=payload)
        assert response.status_code == 200

        data = response.json()
        # Проверяем query-параметр
        assert data["args"]["source"] == "pytest"
        # Проверяем тело
        assert data["json"]["message"] == "hello"
