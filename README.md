# Тестирование API Stellar Burgers

Проект для тестирования API сервиса Stellar Burgers. Проект содержит автотесты для проверки основных эндпоинтов API.

## 📋 Содержание

- [Требования](#требования)
- [Установка](#установка)
- [Структура проекта](#структура-проекта)
- [Запуск тестов](#запуск-тестов)
- [Просмотр отчётов Allure](#просмотр-отчётов-allure)
- [Описание тестов](#описание-тестов)

## 🔧 Требования

- Python 3.10 или выше
- pip (менеджер пакетов Python)
- Java 8+ (для генерации Allure отчётов)

## 📦 Установка

1. Клонируйте репозиторий или скачайте проект
2. Установите зависимости:

```bash
pip install -r requirements.txt
```

3. Установите Allure (для просмотра отчётов):

**Windows (через Scoop):**
```bash
scoop install allure
```

**macOS (через Homebrew):**
```bash
brew install allure
```

**Linux (через npm):**
```bash
npm install -g allure-commandline
```

## 📁 Структура проекта

```
.
├── config/                 # Конфигурация проекта
│   ├── config.py          # URL эндпоинтов API
│   └── error_messages.py  # Константы сообщений об ошибках
├── helpers/               # Вспомогательные модули
│   ├── api_client.py      # Клиент для работы с API
│   ├── common_generator.py # Общие генераторы данных
│   ├── order_generator.py # Генераторы данных для заказов
│   └── user_generator.py  # Генераторы данных для пользователей
├── tests/                 # Тесты
│   ├── Orders/           # Тесты для работы с заказами
│   │   ├── test_create_order.py
│   │   └── test_get_order.py
│   └── User/             # Тесты для работы с пользователями
│       ├── test_registration.py
│       ├── test_user_login.py
│       ├── test_user_change_data.py
│       └── test_user_delete.py
├── conftest.py           # Конфигурация pytest и фикстуры
├── pytest.ini            # Настройки pytest
├── requirements.txt       # Зависимости проекта
└── README.md             # Документация
```

## 🚀 Запуск тестов

### Запуск всех тестов

```bash
pytest
```

или

```bash
python -m pytest
```

### Запуск тестов с подробным выводом

```bash
pytest -v
```

### Запуск конкретного теста

```bash
pytest tests/User/test_registration.py
```

### Запуск конкретного класса тестов

```bash
pytest tests/User/test_registration.py::TestRegistration
```

### Запуск конкретного теста

```bash
pytest tests/User/test_registration.py::TestRegistration::test_registration
```

### Запуск тестов с генерацией Allure отчёта

```bash
pytest --alluredir=allure-results
```

## 📊 Просмотр отчётов Allure

После запуска тестов с параметром `--alluredir=allure-results` отчёт будет сохранён в папке `allure-results`.

### Открыть отчёт в браузере

```bash
allure serve allure-results
```

Команда запустит локальный сервер и автоматически откроет отчёт в браузере по умолчанию.

### Сгенерировать статический отчёт

```bash
allure generate allure-results -o allure-report
```

Отчёт будет сохранён в папке `allure-report`. Для просмотра откройте файл `allure-report/index.html` в браузере.

## 📝 Описание тестов

### Тесты пользователя (User API)

#### 1. Регистрация пользователя (`TestRegistration`)

- **test_registration** — создание уникального пользователя
- **test_register_user_with_missing_required_field** — создание пользователя без обязательного поля (name, email, password)
- **test_existed_user_registration** — создание пользователя с уже существующим email

#### 2. Авторизация пользователя (`TestUserLogin`)

- **test_user_login** — логин под существующим пользователем
- **test_user_login_incorrect_login_password** — логин с неверным email или паролем

#### 3. Изменение данных пользователя (`TestChangeUserData`)

- **test_change_user_data_each_field** — изменение каждого поля отдельно (name, email, password) с авторизацией
- **test_change_user_data** — изменение всех полей одновременно с авторизацией
- **test_change_user_data_unauthorized_each_field** — изменение каждого поля без авторизации
- **test_change_user_data_unauthorized** — изменение данных без авторизации

#### 4. Удаление пользователя (`TestUserDelete`)

- **test_delete_user** — удаление существующего пользователя

### Тесты заказов (Order API)

#### 1. Создание заказа (`TestCreateOrder`)

- **test_create_order** — создание заказа с ингредиентами с авторизацией
- **test_create_order_unauthorized** — создание заказа с ингредиентами без авторизации
- **test_create_order_without_ingredients** — создание заказа без ингредиентов с авторизацией
- **test_create_order_unauthorized_without_ingredients** — создание заказа без ингредиентов без авторизации
- **test_create_order_invalid_ingredients** — создание заказа с неверным хешем ингредиентов

#### 2. Получение заказов (`TestGetOrder`)

- **test_get_order** — получение списка заказов авторизованного пользователя
- **test_get_order_unauthorized** — получение списка заказов неавторизованного пользователя

## 📊 Статистика тестов

- **Всего тестов**: 24
- **Тестов пользователя**: 16
- **Тестов заказов**: 8

## 🔍 Особенности реализации

- Все тесты независимы друг от друга
- Данные создаются перед тестом и удаляются после его выполнения
- Используются фикстуры pytest для подготовки данных
- Все сообщения об ошибках вынесены в константы (`config/error_messages.py`)
- Единообразные сообщения в assert для удобного анализа ошибок
- Подробные шаги в Allure для наглядности выполнения тестов

## 🛠️ Используемые технологии

- **pytest** — фреймворк для тестирования
- **requests** — библиотека для HTTP-запросов
- **allure-pytest** — интеграция Allure с pytest

## 📌 Примечания

- Все тесты проверяют как статус код ответа, так и тело ответа
- Тесты используют реальное API по адресу: `https://stellarburgers.education-services.ru/api`
- После выполнения тестов создаются пользователи и заказы, которые автоматически удаляются фикстурами
- Отчёты Allure сохраняются в папку `allure-results` (добавьте её в `.gitignore`)

## 🔗 Полезные ссылки

- [Документация pytest](https://docs.pytest.org/)
- [Документация Allure](https://docs.qameta.io/allure/)
- [Документация requests](https://requests.readthedocs.io/)

#   D i p l o m _ 2  
 