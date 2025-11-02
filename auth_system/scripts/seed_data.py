import os
import sys
import django
import datetime

# Добавляем путь к проекту
project_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(project_path)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'auth_system.settings')
django.setup()

from users.models import Role, BusinessElement, AccessRule, User


def create_initial_data():
    print("Создание начальных данных...")

    # Создаем роли
    roles_data = [
        {'name': 'admin', 'description': 'Администратор с полным доступом'},
        {'name': 'manager', 'description': 'Менеджер с расширенными правами'},
        {'name': 'user', 'description': 'Обычный пользователь'},
    ]

    roles = {}
    for role_data in roles_data:
        role, created = Role.objects.get_or_create(name=role_data['name'], defaults=role_data)
        roles[role.name] = role
        print(f"Роль создана: {role.name}")

    # Создаем бизнес-элементы
    elements_data = [
        {'name': 'users', 'description': 'Управление пользователями'},
        {'name': 'products', 'description': 'Каталог товаров'},
        {'name': 'orders', 'description': 'Заказы клиентов'},
        {'name': 'access_rules', 'description': 'Правила доступа'},
    ]

    elements = {}
    for element_data in elements_data:
        element, created = BusinessElement.objects.get_or_create(name=element_data['name'], defaults=element_data)
        elements[element.name] = element
        print(f"Бизнес-элемент создан: {element.name}")

    # Создаем правила доступа для админа
    for element in elements.values():
        AccessRule.objects.get_or_create(
            role=roles['admin'],
            element=element,
            defaults={
                'read_permission': True,
                'read_all_permission': True,
                'create_permission': True,
                'update_permission': True,
                'update_all_permission': True,
                'delete_permission': True,
                'delete_all_permission': True,
            }
        )
    print("Правила доступа для админа созданы")

    # Правила для обычного пользователя
    AccessRule.objects.get_or_create(
        role=roles['user'],
        element=elements['products'],
        defaults={
            'read_permission': True,
            'read_all_permission': False,
            'create_permission': False,
            'update_permission': False,
            'update_all_permission': False,
            'delete_permission': False,
            'delete_all_permission': False,
        }
    )

    AccessRule.objects.get_or_create(
        role=roles['user'],
        element=elements['orders'],
        defaults={
            'read_permission': True,
            'read_all_permission': False,
            'create_permission': True,
            'update_permission': True,
            'update_all_permission': False,
            'delete_permission': False,
            'delete_all_permission': False,
        }
    )
    print("Правила доступа для пользователя созданы")

    # Создаем тестового админа
    admin_user, created = User.objects.get_or_create(
        email='admin@example.com',
        defaults={
            'first_name': 'Админ',
            'last_name': 'Пользователь',
            'role': roles['admin'],
            'is_active': True,
        }
    )
    if created:
        admin_user.set_password('admin123')
        admin_user.save()
        print("Администратор создан: admin@example.com / admin123")

    # Создаем тестового обычного пользователя
    regular_user, created = User.objects.get_or_create(
        email='user@example.com',
        defaults={
            'first_name': 'Обычный',
            'last_name': 'Пользователь',
            'role': roles['user'],
            'is_active': True,
        }
    )
    if created:
        regular_user.set_password('user123')
        regular_user.save()
        print("Пользователь создан: user@example.com / user123")

    print("\nНачальные данные успешно созданы!")
    print("\nТестовые пользователи:")
    print("Админ: admin@example.com / admin123")
    print("Пользователь: user@example.com / user123")


if __name__ == '__main__':
    create_initial_data()