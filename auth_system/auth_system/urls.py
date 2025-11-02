from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse

def home_view(request):
    return JsonResponse({
        'message': 'Система аутентификации и авторизации',
        'endpoints': {
            'auth': '/api/auth/',
            'permissions': '/api/permissions/',
            'mock_data': '/api/mock/',
            'admin': '/admin/'
        }
    })

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('auth_app.urls')),
    path('api/permissions/', include('permissions.urls')),
    path('api/mock/', include('mock.urls')),
    path('', home_view, name='home'),
]