from rest_framework.views import APIView
from rest_framework.response import Response
from permissions.permissions import permission_required


class ProductsView(APIView):
    @permission_required('products', 'read')
    def get(self, request):
        products = [
            {'id': 1, 'name': 'Product 1', 'owner_id': 1},
            {'id': 2, 'name': 'Product 2', 'owner_id': 2},
            {'id': 3, 'name': 'Product 3', 'owner_id': 1},
        ]
        return Response(products)

    @permission_required('products', 'create')
    def post(self, request):
        return Response({'message': 'Product created successfully'})


class OrdersView(APIView):
    @permission_required('orders', 'read')
    def get(self, request):
        orders = [
            {'id': 1, 'order_number': 'ORD-001', 'owner_id': 1},
            {'id': 2, 'order_number': 'ORD-002', 'owner_id': 2},
        ]
        return Response(orders)


class UsersView(APIView):
    @permission_required('users', 'read')
    def get(self, request):
        users = [
            {'id': 1, 'name': 'User 1', 'email': 'user1@example.com'},
            {'id': 2, 'name': 'User 2', 'email': 'user2@example.com'},
        ]
        return Response(users)