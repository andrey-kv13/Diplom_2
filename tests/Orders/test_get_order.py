import allure
from helpers.api_client import ApiClient
from helpers.order_generator import OrderGenerator
from config.error_messages import ErrorMessages, AssertMessages

@allure.suite("Получение заказа")
class TestGetOrder:
    
    @allure.epic("Order API")
    @allure.feature("Получение заказов пользователя")
    @allure.title("Получение заказов пользователя: позитивный кейс с авторизацией")
    @allure.description("Тест проверяет успешное получение списка заказов авторизованного пользователя")
    def test_get_order(self, create_and_delete_user):
        with allure.step("Подготовить тестовые данные"):
            headers = OrderGenerator.create_order(create_and_delete_user)
        
        with allure.step("Отправить запрос на получение списка заказов пользователя"):
            response = ApiClient.get_request_order_user(headers)
        
        with allure.step("Проверить статус код ответа"):
            assert response.status_code == 200, (
                AssertMessages.STATUS_CODE_MISMATCH.format(expected=200, actual=response.status_code)
            )
            
        with allure.step("Проверить тело ответа с заказами"):
            response_data = response.json()
            assert response_data.get('success'), (
                AssertMessages.SUCCESS_TRUE_EXPECTED.format(actual=response_data.get('success'))
            )
            assert 'orders' in response_data, (
                AssertMessages.FIELD_MISSING.format(field_name='orders')
            )
            assert len(response_data['orders']) > 0, (
                AssertMessages.LIST_EMPTY.format(list_name='заказов')
            )
            assert 'Флюоресцентный бургер' in response_data['orders'][0]['name'], (
                AssertMessages.ORDER_NAME_NOT_CONTAINS.format(
                    expected_name='Флюоресцентный бургер',
                    actual_name=response_data['orders'][0]['name']
                )
            )
    
    @allure.epic("Order API")
    @allure.feature("Получение заказов пользователя")
    @allure.title("Получение заказов пользователя: негативный кейс без авторизации")
    @allure.description("Тест проверяет обработку ошибки при получении списка заказов неавторизованным пользователем")
    def test_get_order_unauthorized(self):
        with allure.step("Подготовить тестовые данные"):
            headers = ""
        
        with allure.step("Отправить запрос на получение списка заказов пользователя"):
            response = ApiClient.get_request_order_user(headers)
        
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

