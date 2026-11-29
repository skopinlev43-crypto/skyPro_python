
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


def test_create_project_idempotency_and_minimal_fields(headers):
    
    #Позитивный тест: Создание проекта только с обязательным полем 'title'
    #и проверка идемпотентности (повторный запрос с тем же idempotencyKey
    #возвращает ID уже созданного проекта).
    
    payload = {
        "title": "Минимальный проект",
        "idempotencyKey": "test-idempotency-key-001",
    }

    # 1. Первый запрос на создание проекта
    first_response = requests.post(
        f"{BASE_URL}{ENDPOINT}", json=payload, headers=headers
    )
    assert (
        first_response.status_code == 201
    ), f"Ожидался статус 201, получен {first_response.status_code}. Ответ: {first_response.text}"

    first_project_id = first_response.json().get("id")
    assert first_project_id, "В первом ответе отсутствует непустой 'id'"

    # 2. Повторный запрос с тем же idempotencyKey
    second_response = requests.post(
        f"{BASE_URL}{ENDPOINT}", json=payload, headers=headers
    )
    assert second_response.status_code in [
        200,
        201,
    ], f"Ожидался статус 200 или 201 при повторном запросе, получен {second_response.status_code}"

    second_project_id = second_response.json().get("id")
    assert (
        second_project_id == first_project_id
    ), f"Идемпотентность нарушена: ожидался id '{first_project_id}', получен '{second_project_id}'"


def test_create_project_negative_missing_title(headers):
    
    #Негативный тест: Попытка создания проекта без обязательного поля 'title'.
    #Ожидаемый результат: ошибка валидации (статус-код 400 или 422).
    
    payload = {
        "users": {"4902b994-b806-4af4-acec-018ea5ea6468": "worker"},
        "idempotencyKey": "test-idempotency-key-002",
    }

    response = requests.post(
        f"{BASE_URL}{ENDPOINT}", json=payload, headers=headers
    )

    assert response.status_code in [
        400,
        422,
    ], f"Ожидался статус 400 или 422 при отсутствии 'title', получен {response.status_code}. Ответ: {response.text}"
    