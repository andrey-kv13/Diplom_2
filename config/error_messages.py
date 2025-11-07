"""Константы с сообщениями об ошибках от API Stellar Burgers"""


class ErrorMessages:
    """Сообщения об ошибках API"""
    
    # Ошибки регистрации пользователя
    REQUIRED_FIELDS_MISSING = "Email, password and name are required fields"
    USER_ALREADY_EXISTS = "User already exists"
    
    # Ошибки авторизации
    INCORRECT_EMAIL_OR_PASSWORD = "email or password are incorrect"
    AUTHORIZATION_REQUIRED = "You should be authorised"
    
    # Сообщения об успехе
    USER_SUCCESSFULLY_REMOVED = "User successfully removed"
    
    # Ошибки заказов
    INGREDIENT_IDS_REQUIRED = "Ingredient ids must be provided"
    INCORRECT_INGREDIENT_IDS = "One or more ids provided are incorrect"


class AssertMessages:
    """Шаблоны сообщений для assert"""
    
    # Статус код
    STATUS_CODE_MISMATCH = "Ожидался статус код {expected}, получен {actual}"
    
    # Success поле
    SUCCESS_TRUE_EXPECTED = "Ожидалось success: True, получено: {actual}"
    SUCCESS_FALSE_EXPECTED = "Ожидалось success: False, получено: {actual}"
    
    # Сообщения об ошибках
    ERROR_MESSAGE_MISMATCH = "Ожидалось сообщение: '{expected}', получено: '{actual}'"
    
    # Поля данных
    FIELD_MISSING = "В ответе отсутствует поле {field_name}"
    FIELD_VALUE_MISMATCH = "Ожидалось {field_name}: '{expected}', получено: '{actual}'"
    
    # Списки
    LIST_EMPTY = "Список {list_name} пуст"
    ORDER_NAME_NOT_CONTAINS = (
        "Ожидалось название заказа содержит '{expected_name}', "
        "получено: '{actual_name}'"
    )

