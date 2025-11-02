# Система управления доступом

## Архитектура

### Модели

#### User (Пользователь)
- Наследуется от AbstractUser
- Дополнительные поля: patronymic, phone, avatar
- Связь с Role через ForeignKey

#### Role (Роль)
- name - название роли
- permissions - JSONField с разрешениями
- is_active - активна ли роль

#### Permission (Разрешение)
- name - название разрешения  
- codename - код разрешения (формат: "app.action_model")
- description - описание

### Основные роли

1. **admin** - полный доступ ко всему
2. **manager** - доступ к управлению пользователями
3. **user** - обычный пользователь
4. **guest** - гость (только просмотр)

## API Endpoints

### Аутентификация
````
POST /api/auth/register/ - Регистрация
POST /api/auth/login/ - Вход
POST /api/auth/logout/ - Выход
GET /api/auth/profile/ - Профиль
````

### Пользователи
````
GET /api/users/ - Список пользователей
POST /api/users/ - Создать пользователя
GET /api/users/{id}/ - Детали пользователя
PUT /api/users/{id}/ - Обновить пользователя
````

### Роли
````
GET /api/roles/ - Список ролей
POST /api/roles/ - Создать роль
GET /api/roles/{id}/ - Детали роли
PUT /api/roles/{id}/ - Обновить роль
````

## Как работает проверка доступа

### Декораторы
```python
@permission_required('users.view_user')
def user_list(request):
    # Только пользователи с правом view_user
    pass

@role_required(['admin', 'manager'])  
def manage_users(request):
    # Только админы и менеджеры
    pass
```
### В коде
```python
if request.user.has_perm('users.delete_user'):
    # Пользователь может удалять юзеров
    user.delete()
```
### Настройка разрешений
##### В админке Django
1. Заходим в /admin/
2. Раздел "Authentication and Authorization"
3. Добавляем разрешения для ролей

##### Программно
```python
from django.contrib.auth.models import Permission

permission = Permission.objects.get(codename='view_user')
role.permissions.add(permission)
```
##### Миграция
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```
Тестирование
```bash
# Регистрация пользователя
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "password123",
    "password_repeat": "password123",
    "first_name": "Иван",
    "last_name": "Петров"
  }'
```