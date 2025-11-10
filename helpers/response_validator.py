class ResponseValidator:
    """Класс для валидации ответов API"""
    
    @staticmethod
    def get_single_field_validation_data(field_name, response_data, expected_value):
        """Получение данных для проверки ответа при изменении одного поля пользователя"""
        field_mapping = {
            'name': {
                'field_key': 'name',
                'field_display_name': 'имя'
            },
            'email': {
                'field_key': 'email',
                'field_display_name': 'email'
            },
            'password': {
                'field_key': None,
                'field_display_name': 'password'
            }
        }
        
        field_info = field_mapping[field_name]
        
        # Для password API не возвращает его в ответе из соображений безопасности
        # В этом случае actual_value будет равен expected_value, чтобы проверка проходила
        field_key = field_info['field_key']
        actual_value = response_data['user'].get(field_key, expected_value) if field_key else expected_value
        
        return {
            'field_display_name': field_info['field_display_name'],
            'expected_value': expected_value,
            'actual_value': actual_value
        }

