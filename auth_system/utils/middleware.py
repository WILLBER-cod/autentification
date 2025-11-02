from django.http import JsonResponse
from users.models import User, UserSession


class AuthenticationMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Пропускаем аутентификацию для публичных эндпоинтов
        public_paths = ['/api/auth/login/', '/api/auth/register/', '/admin/']

        if any(request.path.startswith(path) for path in public_paths):
            request.user = None
            return self.get_response(request)

        # Получаем токен из заголовка Authorization
        auth_header = request.headers.get('Authorization', '')
        if auth_header and auth_header.startswith('Bearer '):
            token = auth_header.split(' ')[1]

            try:
                # Проверяем токен через сессии
                session = UserSession.objects.get(session_token=token)
                if session.is_valid():
                    request.user = session.user
                    request.session = session
                else:
                    session.delete()
                    request.user = None
            except UserSession.DoesNotExist:
                # Если сессии нет, пробуем верифицировать токен напрямую
                request.user = User.verify_token(token)

        # Если пользователь не аутентифицирован и путь требует аутентификации
        if not hasattr(request, 'user') or not request.user:
            request.user = None
            if not any(request.path.startswith(path) for path in public_paths):
                return JsonResponse(
                    {'error': 'Authentication required'},
                    status=401
                )

        return self.get_response(request)