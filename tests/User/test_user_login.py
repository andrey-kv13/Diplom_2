import pytest
from helpers.user_generator import UserGenerator
from helpers.api_client import ApiClient
from config.error_messages import ErrorMessages, AssertMessages
import allure

@allure.suite("Авторизация")
class TestUserLogin:
    
    @allure.epic("User API")
    @allure.feature("Авторизация пользователя")
    @allure.title("Авторизация пользователя: позитивный кейс")
    @allure.description("Тест проверяет успешную авторизацию существующего пользователя")
    def test_user_login(self):
        with allure.step("Подготовить тестовые данные"):
            payload = UserGenerator.register_new_user()
        
        with allure.step("Отправить запрос на авторизацию пользователя"):
            response = ApiClient.post_request_login_user(payload)
        
        with allure.step("Проверить статус код ответа"):
            assert response.status_code == 200, (
                AssertMessages.STATUS_CODE_MISMATCH.format(expected=200, actual=response.status_code)
            )
        
        with allure.step("Проверить наличие accessToken в ответе"):
            response_data = response.json()
            assert 'accessToken' in response_data, (
                AssertMessages.FIELD_MISSING.format(field_name='accessToken')
            )
            assert 'Bearer' in response_data['accessToken'], (
                AssertMessages.FIELD_VALUE_MISMATCH.format(
                    field_name="accessToken",
                    expected="Bearer ...",
                    actual=response_data['accessToken']
                )
            )
        
        with allure.step("Очистка: удалить созданного пользователя"):
            headers = UserGenerator.get_user_auth_token(payload)
            ApiClient.post_request_delete_user(headers)

    
    @allure.epic("User API")
    @allure.feature("Авторизация пользователя")
    @allure.title("Авторизация пользователя: негативный кейс - неверный {incorrect_field}")
    @allure.description("Тест проверяет обработку ошибки при авторизации с неверным email или паролем")
    @pytest.mark.parametrize('incorrect_field, status_code, expected_message', [
        ("email", 401, ErrorMessages.INCORRECT_EMAIL_OR_PASSWORD),
        ("password", 401, ErrorMessages.INCORRECT_EMAIL_OR_PASSWORD)
    ], 
    ids=['incorrect_email', 'incorrect_password'])
    def test_user_login_incorrect_login_password(self, incorrect_field, status_code, expected_message):
        with allure.step("Подготовить тестовые данные"):
            payload = UserGenerator.generate_user_with_missing_field(incorrect_field)
        
        with allure.step("Отправить запрос на авторизацию пользователя"):
            response = ApiClient.post_request_login_user(payload)
        
        with allure.step("Проверить статус код ответа"):
            assert response.status_code == status_code, (
                AssertMessages.STATUS_CODE_MISMATCH.format(expected=status_code, actual=response.status_code)
            )
        
        with allure.step("Проверить сообщение об ошибке в ответе"):
            response_data = response.json()
            actual_message = response_data.get('message', '')
            assert actual_message == expected_message, (
                AssertMessages.ERROR_MESSAGE_MISMATCH.format(expected=expected_message, actual=actual_message)
            )

