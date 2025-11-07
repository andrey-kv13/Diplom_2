from helpers.api_client import ApiClient
from helpers.common_generator import CommonGenerator

class UserGenerator:
    
    @staticmethod
    def generate_user_data(email=None, password=None, name=None):
        """Генерация данных для создания пользователя"""
        return {
            "name": name or CommonGenerator.generate_random_string(10),
            "email": email or f'{CommonGenerator.generate_random_string(10)}@yandex.ru',
            "password": password or CommonGenerator.generate_random_string(10),
        }
    
    @staticmethod
    def register_new_user():
        """Регистрация нового пользователя в системе"""
        payload = UserGenerator.generate_user_data()
        
        response = ApiClient.post_request_create_user(payload)
        
        if response.status_code == 200:
            return payload
        else:
            return None
    
    @staticmethod
    def generate_user_with_missing_field(missing_field):
        """Генерация данных пользователя с отсутствующим полем"""
        payload = UserGenerator.generate_user_data()
        payload.pop(missing_field, None)
        return payload
    
    @staticmethod
    def get_user_auth_token(payload):
        """Получение токена пользователя"""
        response = ApiClient.post_request_login_user(payload)
        auth_token =  response.json()['accessToken']
        auth_token = auth_token.replace('Bearer ', '', 1)
        headers = {
            "Authorization": f"Bearer {auth_token}"
        }
        return headers
    
    @staticmethod
    def generate_single_field_payload(field_name):
        """Генерация payload с одним полем для изменения данных пользователя"""
        user_data = UserGenerator.generate_user_data()
        field_mapping = {
            'name': {'name': user_data['name']},
            'email': {'email': user_data['email']},
            'password': {'password': user_data['password']}
        }
        return field_mapping[field_name]

