from django.http import JsonResponse
from users.models import AccessRule, BusinessElement
import logging

logger = logging.getLogger(__name__)


class PermissionSystem:
    @staticmethod
    def check_permission(user, element_name, action, is_owner=False):
        """
        Проверка разрешений для пользователя
        """
        if not user or not user.is_active:
            logger.warning(f"Permission denied: user not active or None")
            return False

        if user.role.name == 'admin':
            logger.debug(f"Admin access granted for {element_name}.{action}")
            return True  # Админу всё разрешено

        try:
            element = BusinessElement.objects.get(name=element_name)
            access_rule = AccessRule.objects.get(role=user.role, element=element)
        except (BusinessElement.DoesNotExist, AccessRule.DoesNotExist):
            logger.warning(f"Permission rule not found for {user.role.name} on {element_name}")
            return False

        # Определяем какое разрешение проверять
        permission_map = {
            'read': ('read_permission', 'read_all_permission'),
            'create': ('create_permission',),
            'update': ('update_permission', 'update_all_permission'),
            'delete': ('delete_permission', 'delete_all_permission'),
        }

        if action not in permission_map:
            logger.warning(f"Unknown action: {action}")
            return False

        permissions = permission_map[action]

        # Если есть разрешение на все объекты
        if len(permissions) > 1 and getattr(access_rule, permissions[1]):
            logger.debug(f"Full permission granted for {element_name}.{action}")
            return True

        # Если есть разрешение только на свои объекты и пользователь является владельцем
        if is_owner and getattr(access_rule, permissions[0]):
            logger.debug(f"Owner permission granted for {element_name}.{action}")
            return True

        logger.warning(f"Permission denied for {user.role.name} on {element_name}.{action}")
        return False


def permission_required(element_name, action):
    """
    Декоратор для проверки разрешений
    """

    def decorator(view_func):
        def wrapped_view(request, *args, **kwargs):
            if not request.user:
                return JsonResponse({'error': 'Authentication required'}, status=401)

            # Определяем является ли пользователь владельцем
            is_owner = False
            if hasattr(request, 'is_owner'):
                is_owner = request.is_owner
            elif 'pk' in kwargs:
                # Простая логика для демонстрации - в реальном приложении нужно доработать
                is_owner = str(request.user.id) == kwargs.get('pk')

            if PermissionSystem.check_permission(request.user, element_name, action, is_owner):
                return view_func(request, *args, **kwargs)
            else:
                return JsonResponse({'error': 'Permission denied'}, status=403)

        return wrapped_view

    return decorator