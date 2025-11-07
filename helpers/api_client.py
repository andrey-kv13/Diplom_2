import requests
from config.config import Config

class ApiClient:

    """USER_REQUESTS""" 
    @staticmethod
    def get_request_user_info(headers):
        return requests.get(Config.USER_GET_INFO_URL, headers = headers)
    
    @staticmethod
    def post_request_create_user(payload):
        return requests.post(Config.USER_CREATE_URL, json = payload)
    
    @staticmethod
    def post_request_login_user(payload):
        return requests.post(Config.USER_LOGIN_URL, json = payload)
    
    @staticmethod
    def post_request_delete_user(headers):
        return requests.delete(Config.USER_DELETE_URL, headers = headers)
    
    @staticmethod
    def patch_request_user_info(headers,payload):
        return requests.patch(Config.USER_GET_INFO_URL, headers = headers, json = payload)
    
    """ORDER_REQUESTS"""
    @staticmethod
    def get_request_ingredients():
        return requests.get(Config.ORDER_INGREDIENTS)
    
    @staticmethod
    def post_request_order_create(headers, payload):
        # Если payload - это список, используем его напрямую, иначе оборачиваем в список
        if isinstance(payload, list):
            ingredients = payload
        else:
            ingredients = [payload] if payload else []
        return requests.post(Config.ORDER_URL, headers = headers, json = {"ingredients": ingredients})
    
    @staticmethod
    def get_request_order_user(headers):
        return requests.get(Config.ORDER_URL, headers = headers)

