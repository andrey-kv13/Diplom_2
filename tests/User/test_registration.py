import allure
from helpers.user_generator import UserGenerator
from helpers.api_client import ApiClient
from config.error_messages import ErrorMessages, AssertMessages
import pytest

@allure.suite("Регистрация")
class TestRegistration:
    
    @allure.epic("User API")
    @allure.feature("Создание пользователя")
    @allure.title("Создание пользователя: позитивный кейс")
    @allure.description("Тест проверяет успешное создание нового уникального пользователя")
    def test_registration(self):
        with allure.step("Подготовить тестовые данные"):
            payload = UserGenerator.generate_user_data()
        with allure.step("Отправить запрос на создание пользователя"):
            response = ApiClient.post_request_create_user(payload)
        with allure.step("Проверить статус код ответа"):
            assert response.status_code == 200, (
                AssertMessages.STATUS_CODE_MISMATCH.format(expected=200, actual=response.status_code) +
                f" Response: {response.text}"
            )
        with allure.step("Проверить тело ответа"):
            response_data = response.json()
            assert response_data.get('success'), (
                AssertMessages.SUCCESS_TRUE_EXPECTED.format(actual=response_data.get('success'))
            )
        
        with allure.step("Очистка: удалить созданного пользователя"):
            headers = UserGenerator.get_user_auth_token(payload)
            ApiClient.post_request_delete_user(headers)
    
    @allure.title("Создание пользователя: негативный кейс - отсутствует поле {missing_field}")
    @allure.description("Тест проверяет обработку ошибки при создании пользователя без обязательного поля")
    @pytest.mark.parametrize('missing_field, status_code, expected_message', [
        ('name', 403, ErrorMessages.REQUIRED_FIELDS_MISSING),
        ('email', 403, ErrorMessages.REQUIRED_FIELDS_MISSING),
        ('password', 403, ErrorMessages.REQUIRED_FIELDS_MISSING)
    ],
    ids=['missing_name_field', 'missing_email_field', 'missing_password_field'])
    def test_register_user_with_missing_required_field(self, missing_field, status_code, expected_message):
        with allure.step("Подготовить тестовые данные"):
            payload = UserGenerator.generate_user_with_missing_field(missing_field)
            
        with allure.step("Отправить запрос на создание пользователя"):
            response = ApiClient.post_request_create_user(payload)
            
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

        
    @allure.title("Создание пользователя: негативный кейс - пользователь уже существует")
    @allure.description("Тест проверяет обработку ошибки при попытке создания пользователя с уже существующим email")
    def test_existed_user_registration(self):
        with allure.step("Подготовить тестовые данные"):
            payload = UserGenerator.register_new_user()
            headers = UserGenerator.get_user_auth_token(payload)
            
        with allure.step("Отправить запрос на создание пользователя с существующим email"):
            response = ApiClient.post_request_create_user(payload)
            
        with allure.step("Проверить статус код ответа"):
            assert response.status_code == 403, (
                AssertMessages.STATUS_CODE_MISMATCH.format(expected=403, actual=response.status_code)
            )
            
        with allure.step("Проверить сообщение об ошибке в ответе"):
            response_data = response.json()
            actual_message = response_data.get('message', '')
            assert actual_message == ErrorMessages.USER_ALREADY_EXISTS, (
                AssertMessages.ERROR_MESSAGE_MISMATCH.format(
                    expected=ErrorMessages.USER_ALREADY_EXISTS, 
                    actual=actual_message
                )
            )
            
        with allure.step("Очистка: удалить созданного пользователя"):
            ApiClient.post_request_delete_user(headers)

