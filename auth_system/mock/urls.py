from django.urls import path
from .views import ProductsView, OrdersView, UsersView

app_name = 'mock'

urlpatterns = [
    path('products/', ProductsView.as_view(), name='products'),
    path('orders/', OrdersView.as_view(), name='orders'),
    path('users/', UsersView.as_view(), name='users'),
]