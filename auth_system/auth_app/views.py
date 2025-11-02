from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
import datetime
from users.models import User, UserSession
from users.serializers import UserRegistrationSerializer, UserProfileSerializer


class RegisterView(APIView):
    def post(self, request):
        serializer = UserRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({
                'message': 'Пользователь успешно зарегистрирован',
                'user': UserProfileSerializer(user).data
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginView(APIView):
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')

        if not email or not password:
            return Response({'error': 'Email и пароль обязательны'}, status=400)

        try:
            user = User.objects.get(email=email, is_active=True)
        except User.DoesNotExist:
            return Response({'error': 'Неверные учетные данные'}, status=401)

        if user.check_password(password):
            session = UserSession.create_session(user)
            return Response({
                'message': 'Вход выполнен успешно',
                'token': session.session_token,
                'user': UserProfileSerializer(user).data
            })
        else:
            return Response({'error': 'Неверные учетные данные'}, status=401)


class LogoutView(APIView):
    def post(self, request):
        if hasattr(request, 'session'):
            request.session.delete()
            return Response({'message': 'Выход выполнен успешно'})
        return Response({'message': 'Нет активной сессии'})


class ProfileView(APIView):
    def get(self, request):
        if not request.user:
            return Response({'error': 'Требуется аутентификация'}, status=401)
        return Response(UserProfileSerializer(request.user).data)

    def put(self, request):
        if not request.user:
            return Response({'error': 'Требуется аутентификация'}, status=401)

        # Не позволяем менять email и пароль через этот endpoint
        data = request.data.copy()
        if 'email' in data:
            del data['email']
        if 'password' in data:
            del data['password']

        serializer = UserProfileSerializer(request.user, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)


class DeleteAccountView(APIView):
    def post(self, request):
        if not request.user:
            return Response({'error': 'Требуется аутентификация'}, status=401)

        # Мягкое удаление
        request.user.is_active = False
        request.user.deleted_at = datetime.datetime.now()
        request.user.save()

        # Завершаем все сессии
        UserSession.objects.filter(user=request.user).delete()

        return Response({'message': 'Аккаунт успешно удален'})