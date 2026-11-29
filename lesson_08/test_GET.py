import pytest
import requests

BASE_URL = "https://ru.yougile.com"
COMPANIES_ENDPOINT = "/api-v2/companies"
AUTH_TOKEN = "JHNLn+4EodnOolsexPJz80P3GFAeKbvUx-zD+GOuGER+ibOlsUizAZujbooLmQ4s"
VALID_COMPANY_ID = "16593724-538e-4619-98f4-c6577de1b5e4"


@pytest.fixture
def headers():
    return {
        "Authorization": f"Bearer {AUTH_TOKEN}",
        "Content-Type": "application/json",
    }


def test_get_company_by_id_positive(headers):
    """
    Позитивный тест: Получение информации о компании по валидному токену и ID.
    """
    response = requests.get(
        f"{BASE_URL}{COMPANIES_ENDPOINT}/{VALID_COMPANY_ID}", headers=headers
    )

    assert (
        response.status_code == 200
    ), f"Ожидался статус 200, получен {response.status_code}. Ответ: {response.text}"

    data = response.json()
    assert (
        data.get("id") == VALID_COMPANY_ID
    ), f"Ожидался id '{VALID_COMPANY_ID}', получен '{data.get('id')}'"
    assert "title" in data, "В ответе отсутствует обязательное поле 'title' компании"


def test_get_company_negative_unauthorized():
    """
    Негативный тест: Попытка получения информации о компании с невалидным токеном.
    Ожидаемый результат: ошибка авторизации (401 или 403).
    """
    invalid_headers = {
        "Authorization": "Bearer invalid_token_0000000000000000000000",
        "Content-Type": "application/json",
    }

    response = requests.get(
        f"{BASE_URL}{COMPANIES_ENDPOINT}/{VALID_COMPANY_ID}", headers=invalid_headers
    )

    assert response.status_code in [
        401,
        403,
    ], f"Ожидался статус ошибки авторизации (401 или 403), получен {response.status_code}. Ответ: {response.text}"
