class Config:
    """Конфигурация URL-адресов для API Stellar Burgers"""
    
    BASE_URL = 'https://stellarburgers.education-services.ru/api'
    
    """Ручки для взаимодействия с пользователем"""
    
    USER_CREATE_URL = f'{BASE_URL}/auth/register'
    # Создание нового пользователя (регистрация в системе)
    # Метод: POST
    # Тело запроса: {"name": "string", "email": "string", "password": "string"}
    # Возвращает: {"success": true, "user": {...}, "accessToken": "Bearer ...", "refreshToken": "..."}
    # Авторизация: не требуется
    
    USER_LOGIN_URL = f'{BASE_URL}/auth/login'
    # Авторизация пользователя в системе
    # Метод: POST
    # Тело запроса: {"email": "string", "password": "string"}
    # Возвращает: {"success": true, "accessToken": "Bearer ...", "refreshToken": "..."}
    # Авторизация: не требуется
    
    USER_GET_INFO_URL = f'{BASE_URL}/auth/user'
    # Получение информации о текущем пользователе
    # Метод: GET
    # Параметры: headers с Authorization token
    # Возвращает: {"success": true, "user": {"email": "...", "name": "..."}}
    # Авторизация: требуется (Bearer token)
    
    USER_DELETE_URL = f'{BASE_URL}/auth/user'
    # Удаление пользователя из системы
    # Метод: DELETE
    # Параметры: headers с Authorization token
    # Возвращает: {"success": true, "message": "User successfully removed"}
    # Авторизация: требуется (Bearer token)
    
    # Обновление информации о пользователе (используется тот же URL, что и USER_GET_INFO_URL)
    # Метод: PATCH
    # Параметры: headers с Authorization token, тело запроса {"name": "string", "email": "string", "password": "string"}
    # Возвращает: {"success": true, "user": {...}}
    # Авторизация: требуется (Bearer token)
    
    """Ручки для взаимодействия с заказами"""
    
    ORDER_URL = f'{BASE_URL}/orders'
    # Создание нового заказа и получение списка заказов пользователя
    # Для создания заказа:
    #   Метод: POST
    #   Тело запроса: {"ingredients": ["id1", "id2", ...]}
    #   Возвращает: {"success": true, "name": "...", "order": {...}}
    #   Авторизация: не требуется (но можно передать token)
    # Для получения списка заказов:
    #   Метод: GET
    #   Параметры: headers с Authorization token (опционально)
    #   Возвращает: {"success": true, "orders": [...]}
    #   Авторизация: требуется для получения заказов конкретного пользователя
    
    ORDER_INGREDIENTS = f'{BASE_URL}/ingredients'
    # Получение списка всех доступных ингредиентов
    # Метод: GET
    # Параметры: не требуются
    # Возвращает: {"success": true, "data": [{"_id": "...", "name": "...", ...}, ...]}
    # Авторизация: не требуется

