import pytest
import allure
from helpers.api_client import ApiClient
from helpers.order_generator import OrderGenerator
from config.error_messages import ErrorMessages, AssertMessages

@allure.suite("Создание заказа")
class TestCreateOrder:
    
    @allure.epic("Order API")
    @allure.feature("Создание заказа")
    @allure.title("Создание заказа: позитивный кейс с авторизацией")
    @allure.description("Тест проверяет успешное создание заказа с ингредиентами авторизованным пользователем")
    def test_create_order(self, create_and_delete_user):
        with allure.step("Подготовить тестовые данные"):
            payload = OrderGenerator.create_ingredients()[0]
            _, headers = create_and_delete_user
        
        with allure.step("Отправить запрос на создание заказа"):
            response = ApiClient.post_request_order_create(headers, payload)
        
        with allure.step("Проверить статус код ответа"):
            assert response.status_code == 200, (
                AssertMessages.STATUS_CODE_MISMATCH.format(expected=200, actual=response.status_code)
            )
            
        with allure.step("Проверить тело ответа с заказом"):
            response_data = response.json()
            assert response_data.get('success'), (
                AssertMessages.SUCCESS_TRUE_EXPECTED.format(actual=response_data.get('success'))
            )
            assert 'name' in response_data, (
                AssertMessages.FIELD_MISSING.format(field_name='name')
            )
            assert 'Флюоресцентный бургер' in response_data['name'], (
                AssertMessages.ORDER_NAME_NOT_CONTAINS.format(
                    expected_name='Флюоресцентный бургер',
                    actual_name=response_data['name']
                )
            )
    
    @allure.epic("Order API")
    @allure.feature("Создание заказа")
    @allure.title("Создание заказа: позитивный кейс без авторизации")
    @allure.description("Тест проверяет успешное создание заказа с ингредиентами неавторизованным пользователем")
    def test_create_order_unauthorized(self):
        with allure.step("Подготовить тестовые данные"):
            payload = OrderGenerator.create_ingredients()[0]
            headers = ""
        
        with allure.step("Отправить запрос на создание заказа"):
            response = ApiClient.post_request_order_create(headers, payload)
        
        with allure.step("Проверить статус код ответа"):
            assert response.status_code == 200, (
                AssertMessages.STATUS_CODE_MISMATCH.format(expected=200, actual=response.status_code)
            )
            
        with allure.step("Проверить тело ответа с заказом"):
            response_data = response.json()
            assert response_data.get('success'), (
                AssertMessages.SUCCESS_TRUE_EXPECTED.format(actual=response_data.get('success'))
            )
            assert 'name' in response_data, (
                AssertMessages.FIELD_MISSING.format(field_name='name')
            )
            assert 'Флюоресцентный бургер' in response_data['name'], (
                AssertMessages.ORDER_NAME_NOT_CONTAINS.format(
                    expected_name='Флюоресцентный бургер',
                    actual_name=response_data['name']
                )
            )
    
    @allure.epic("Order API")
    @allure.feature("Создание заказа")
    @allure.title("Создание заказа: негативный кейс - без ингредиентов")
    @allure.description("Тест проверяет обработку ошибки при создании заказа без ингредиентов с авторизацией")
    def test_create_order_without_ingredients(self, create_and_delete_user):
        with allure.step("Подготовить тестовые данные"):
            _, headers = create_and_delete_user
            payload = []  # Пустой массив ингредиентов
        
        with allure.step("Отправить запрос на создание заказа"):
            response = ApiClient.post_request_order_create(headers, payload)
        
        with allure.step("Проверить статус код ответа"):
            assert response.status_code == 400, (
                AssertMessages.STATUS_CODE_MISMATCH.format(expected=400, actual=response.status_code)
            )
        
        with allure.step("Проверить тело ответа об ошибке"):
            response_data = response.json()
            assert not response_data.get('success'), (
                AssertMessages.SUCCESS_FALSE_EXPECTED.format(actual=response_data.get('success'))
            )
    
    @allure.epic("Order API")
    @allure.feature("Создание заказа")
    @allure.title("Создание заказа: негативный кейс - без ингредиентов и без авторизации")
    @allure.description("Тест проверяет обработку ошибки при создании заказа без ингредиентов неавторизованным пользователем")
    def test_create_order_unauthorized_without_ingredients(self):
        with allure.step("Подготовить тестовые данные"):
            payload = []  # Пустой массив ингредиентов
            headers = ""
        
        with allure.step("Отправить запрос на создание заказа"):
            response = ApiClient.post_request_order_create(headers, payload)
        
        with allure.step("Проверить статус код ответа"):
            assert response.status_code == 400, (
                AssertMessages.STATUS_CODE_MISMATCH.format(expected=400, actual=response.status_code)
            )
        
        with allure.step("Проверить тело ответа об ошибке"):
            response_data = response.json()
            assert not response_data.get('success'), (
                AssertMessages.SUCCESS_FALSE_EXPECTED.format(actual=response_data.get('success'))
            )
    
    @allure.epic("Order API")
    @allure.feature("Создание заказа")
    @allure.title("Создание заказа: негативный кейс - неверный хеш ингредиентов")
    @allure.description("Тест проверяет обработку ошибки при создании заказа с неверным хешем ингредиентов")
    @pytest.mark.parametrize('ingredients, status_code, expected_message', [
        (["61c0c5a71d1f82001bdaba6d"], 400, ErrorMessages.INCORRECT_INGREDIENT_IDS)],
        ids=['incorrect_ingredient_id'])
    def test_create_order_invalid_ingredients(self, ingredients, status_code, expected_message):
        with allure.step("Подготовить тестовые данные"):
            payload = ingredients
            headers = ""
        
        with allure.step("Отправить запрос на создание заказа"):
            response = ApiClient.post_request_order_create(headers, payload)
        
        with allure.step("Проверить статус код ответа"):
            assert response.status_code == status_code, (
                AssertMessages.STATUS_CODE_MISMATCH.format(expected=status_code, actual=response.status_code)
            )
        
        with allure.step("Проверить сообщение об ошибке в ответе"):
            response_data = response.json()
            assert not response_data.get('success'), (
                AssertMessages.SUCCESS_FALSE_EXPECTED.format(actual=response_data.get('success'))
            )
            actual_message = response_data.get('message', '')
            assert actual_message == expected_message, (
                AssertMessages.ERROR_MESSAGE_MISMATCH.format(expected=expected_message, actual=actual_message)
            )

