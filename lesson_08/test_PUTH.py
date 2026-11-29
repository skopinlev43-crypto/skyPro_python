import time
import pytest
import requests

BASE_URL = "https://ru.yougile.com"
ENDPOINT = "/api-v2/projects"
AUTH_TOKEN = "JHNLn+4EodnOolsexPJz80P3GFAeKbvUx-zD+GOuGER+ibOlsUizAZujbooLmQ4s"


@pytest.fixture
def headers():
    return {
        "Authorization": f"Bearer {AUTH_TOKEN}",
        "Content-Type": "application/json",
    }


@pytest.fixture
def created_project_id(headers):
    """Фикстура для создания тестового проекта перед запуском PUT-теста."""
    payload = {"title": "Проект до изменения"}
    response = requests.post(f"{BASE_URL}{ENDPOINT}", json=payload, headers=headers)
    assert response.status_code == 201
    return response.json().get("id")


def test_update_project_positive(headers, created_project_id):
    """
    Позитивный тест: Успешное изменение названия проекта через PUT-запрос
    и проверка обновления данных через GET.
    """
    new_title = f"Обновлённое название проекта {int(time.time())}"
    update_payload = {
        "title": new_title,
        "deleted": False,
    }

    # 1. Отправляем PUT-запрос на изменение проекта
    put_response = requests.put(
        f"{BASE_URL}{ENDPOINT}/{created_project_id}",
        json=update_payload,
        headers=headers,
    )
    assert (
        put_response.status_code == 200
    ), f"Ожидался статус 200, получен {put_response.status_code}. Ответ: {put_response.text}"

    assert put_response.json().get("id") == created_project_id

    # 2. Проверяем через GET, что название действительно изменилось
    get_response = requests.get(
        f"{BASE_URL}{ENDPOINT}/{created_project_id}", headers=headers
    )
    assert get_response.status_code == 200
    assert (
        get_response.json().get("title") == new_title
    ), f"Название не обновилось: получено '{get_response.json().get('title')}'"


def test_update_project_negative_nonexistent_id(headers):
    """
    Негативный тест: Попытка изменить проект с несуществующим UUID.
    Ожидаемый результат: ошибка (статус-код 404 или 400).
    """
    fake_project_id = "00000000-0000-0000-0000-000000000000"
    update_payload = {
        "title": "Попытка обновления несуществующего проекта",
    }

    response = requests.put(
        f"{BASE_URL}{ENDPOINT}/{fake_project_id}",
        json=update_payload,
        headers=headers,
    )

    assert response.status_code in [
        400,
        404,
    ], f"Ожидался статус 400 или 404 для несуществующего ID, получен {response.status_code}. Ответ: {response.text}"
