import os
import pytest
from helpers.api_client import ApiClient
from helpers.user_generator import UserGenerator

def pytest_configure():
    """Настройка путей перед выполнением тестов"""
    project_root = os.path.dirname(os.path.abspath(__file__))
    print(f"Project root added to path: {project_root}")


@pytest.fixture
def create_and_delete_user():
    """
    Фикстура для создания пользователя перед тестом и удаления после теста.
    
    Returns:
        tuple: (payload, headers) - данные пользователя и заголовки авторизации
    """
    # Создаём пользователя
    payload = UserGenerator.register_new_user()
    
    # Авторизуемся
    ApiClient.post_request_login_user(payload)
    
    # Получаем заголовки с токеном
    headers = UserGenerator.get_user_auth_token(payload)
    
    # Передаём данные тесту
    yield payload, headers
    
    # Очистка после теста - удаляем пользователя
    ApiClient.post_request_delete_user(headers)

