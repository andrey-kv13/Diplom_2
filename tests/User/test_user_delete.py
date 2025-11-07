import allure
from helpers.user_generator import UserGenerator
from helpers.api_client import ApiClient
from config.error_messages import ErrorMessages, AssertMessages


@allure.suite("Удаление")
class TestUserDelete:
    
    @allure.title("Удаление пользователя")
    @allure.description("Тест проверяет удаление существующего пользователя")
    def test_delete_user(self):
        with allure.step("Подготовить тестовые данные"):
            payload = UserGenerator.register_new_user()

        with allure.step("Авторизоваться в системе"):
            ApiClient.post_request_login_user(payload)

        with allure.step("Получить токен"):
            headers = UserGenerator.get_user_auth_token(payload)
        
        with allure.step("Получить информацию о пользователе до удаления"):
            get_user_info_before_delete = ApiClient.get_request_user_info(headers)
        
        with allure.step("Отправить запрос на удаление пользователя из системы"):
            delete_response = ApiClient.post_request_delete_user(headers)
        
        with allure.step("Проверить статус код удаления"):
            assert delete_response.status_code == 202, (
                AssertMessages.STATUS_CODE_MISMATCH.format(expected=202, actual=delete_response.status_code)
            )
        
        with allure.step("Получить информацию о пользователе после удаления"):
            get_user_info_after_delete = ApiClient.get_request_user_info(headers)
        
        with allure.step("Проверить сообщение об успехе в ответе"):
            response_data = delete_response.json()
            actual_message = response_data.get('message', '')
            assert actual_message == ErrorMessages.USER_SUCCESSFULLY_REMOVED, (
                AssertMessages.ERROR_MESSAGE_MISMATCH.format(
                    expected=ErrorMessages.USER_SUCCESSFULLY_REMOVED,
                    actual=actual_message
                )
            )
        
        with allure.step("Проверить, что информация о пользователе отсутствует"):
            assert get_user_info_after_delete.status_code == 404, (
                AssertMessages.STATUS_CODE_MISMATCH.format(
                    expected=404,
                    actual=get_user_info_after_delete.status_code
                ) + " (пользователь должен быть удалён)"
            )
            assert get_user_info_before_delete.status_code != get_user_info_after_delete.status_code, (
                "Статус код должен отличаться: до удаления 200, после удаления 404"
            )

