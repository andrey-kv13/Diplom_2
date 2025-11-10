from helpers.api_client import ApiClient


class OrderGenerator:
    
    @staticmethod
    def create_ingredients():
        response = ApiClient.get_request_ingredients()
        response_data = response.json()

        # Извлекаем список id из массива ингредиентов
        ingredient_ids = []
        for ingredient in response_data['data']:
            if '_id' in ingredient:
                ingredient_ids.append(ingredient['_id'])
        
        return ingredient_ids
    
    @staticmethod
    def create_order(create_and_delete_user):
        payload = OrderGenerator.create_ingredients()[0]
        _, headers = create_and_delete_user
        ApiClient.post_request_order_create(headers, payload)
        return headers

