from helpers.api_client import ApiClient
from helpers.user_generator import UserGenerator
from helpers.response_validator import ResponseValidator
from config.error_messages import ErrorMessages, AssertMessages
import allure
import pytest

@allure.suite("Изменение данных")
class TestChangeUserData:
    
    @allure.epic("User API")
    @allure.feature("Изменение данных пользователя")
    @allure.title("Изменение данных пользователя: изменение поля {field_name}")
    @allure.description("Тест проверяет возможность изменения каждого поля пользователя отдельно с авторизацией")
    @pytest.mark.parametrize('field_name', ['name', 'email', 'password'])
    def test_change_user_data_each_field(self, create_and_delete_user, field_name):
        with allure.step("Подготовить тестовые данные"):
            payload_original, headers = create_and_delete_user
            payload = UserGenerator.generate_single_field_payload(field_name)
        
        with allure.step("Отправить запрос на обновление данных пользователя"):
            response = ApiClient.patch_request_user_info(headers, payload)
        
        with allure.step("Проверить статус код ответа"):
            assert response.status_code == 200, (
                AssertMessages.STATUS_CODE_MISMATCH.format(expected=200, actual=response.status_code)
            )

        with allure.step("Проверить данные после обновления"):
            response_data = response.json()
            assert response_data.get('success'), (
                AssertMessages.SUCCESS_TRUE_EXPECTED.format(actual=response_data.get('success'))
            )
            expected_value = payload[field_name]
            validation_data = ResponseValidator.get_single_field_validation_data(field_name, response_data, expected_value)
            assert validation_data['actual_value'] == validation_data['expected_value'], (
                AssertMessages.FIELD_VALUE_MISMATCH.format(
                    field_name=validation_data['field_display_name'],
                    expected=validation_data['expected_value'],
                    actual=validation_data['actual_value']
                )
            )
    
    @allure.epic("User API")
    @allure.feature("Изменение данных пользователя")
    @allure.title("Изменение данных пользователя: изменение всех полей одновременно")
    @allure.description("Тест проверяет возможность изменения всех данных пользователя одновременно с авторизацией")
    def test_change_user_data(self, create_and_delete_user):
        with allure.step("Подготовить тестовые данные"):
            _, headers = create_and_delete_user
            payload = UserGenerator.generate_user_data()
        
        with allure.step("Отправить запрос на обновление данных пользователя"):
            response = ApiClient.patch_request_user_info(headers, payload)
        
        with allure.step("Проверить статус код ответа"):
            assert response.status_code == 200, (
                AssertMessages.STATUS_CODE_MISMATCH.format(expected=200, actual=response.status_code)
            )

        with allure.step("Проверить данные после обновления"):
            response_data = response.json()
            assert response_data.get('success'), (
                AssertMessages.SUCCESS_TRUE_EXPECTED.format(actual=response_data.get('success'))
            )
            assert response_data['user']['email'] == payload['email'], (
                AssertMessages.FIELD_VALUE_MISMATCH.format(
                    field_name="email",
                    expected=payload['email'],
                    actual=response_data['user']['email']
                )
            )
            assert response_data['user']['name'] == payload['name'], (
                AssertMessages.FIELD_VALUE_MISMATCH.format(
                    field_name="имя",
                    expected=payload['name'],
                    actual=response_data['user']['name']
                )
            )
    
    @allure.epic("User API")
    @allure.feature("Изменение данных пользователя")
    @allure.title("Изменение данных пользователя: без авторизации - изменение поля {field_name}")
    @allure.description("Тест проверяет обработку ошибки при изменении данных пользователя без авторизации для каждого поля")
    @pytest.mark.parametrize('field_name', ['name', 'email', 'password'])
    def test_change_user_data_unauthorized_each_field(self, field_name):
        with allure.step("Подготовить тестовые данные"):
            headers = ''
            payload = UserGenerator.generate_single_field_payload(field_name)
        
        with allure.step("Отправить запрос на обновление данных пользователя"):
            response = ApiClient.patch_request_user_info(headers, payload)
        
        with allure.step("Проверить статус код ответа"):
            assert response.status_code == 401, (
                AssertMessages.STATUS_CODE_MISMATCH.format(expected=401, actual=response.status_code)
            )
        
        with allure.step("Проверить сообщение об ошибке в ответе"):
            response_data = response.json()
            actual_message = response_data.get('message', '')
            assert actual_message == ErrorMessages.AUTHORIZATION_REQUIRED, (
                AssertMessages.ERROR_MESSAGE_MISMATCH.format(
                    expected=ErrorMessages.AUTHORIZATION_REQUIRED,
                    actual=actual_message
                )
            )
    
    @allure.epic("User API")
    @allure.feature("Изменение данных пользователя")
    @allure.title("Изменение данных пользователя: без авторизации")
    @allure.description("Тест проверяет обработку ошибки при изменении данных пользователя без авторизации")
    def test_change_user_data_unauthorized(self):
        with allure.step("Подготовить тестовые данные"):
            headers = ''
            payload = UserGenerator.register_new_user()
        
        with allure.step("Отправить запрос на обновление данных пользователя"):
            response = ApiClient.patch_request_user_info(headers, payload)
        
        with allure.step("Проверить статус код ответа"):
            assert response.status_code == 401, (
                AssertMessages.STATUS_CODE_MISMATCH.format(expected=401, actual=response.status_code)
            )
        
        with allure.step("Проверить сообщение об ошибке в ответе"):
            response_data = response.json()
            actual_message = response_data.get('message', '')
            assert actual_message == ErrorMessages.AUTHORIZATION_REQUIRED, (
                AssertMessages.ERROR_MESSAGE_MISMATCH.format(
                    expected=ErrorMessages.AUTHORIZATION_REQUIRED,
                    actual=actual_message
                )
            )

