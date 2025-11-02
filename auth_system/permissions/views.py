from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from users.models import Role, BusinessElement, AccessRule
from users.serializers import RoleSerializer, BusinessElementSerializer, AccessRuleSerializer
from .permissions import permission_required


class RoleListView(APIView):
    @permission_required('access_rules', 'read')
    def get(self, request):
        roles = Role.objects.all()
        serializer = RoleSerializer(roles, many=True)
        return Response(serializer.data)


class BusinessElementListView(APIView):
    @permission_required('access_rules', 'read')
    def get(self, request):
        elements = BusinessElement.objects.all()
        serializer = BusinessElementSerializer(elements, many=True)
        return Response(serializer.data)


class AccessRuleListView(APIView):
    @permission_required('access_rules', 'read')
    def get(self, request):
        rules = AccessRule.objects.all()
        serializer = AccessRuleSerializer(rules, many=True)
        return Response(serializer.data)

    @permission_required('access_rules', 'create')
    def post(self, request):
        serializer = AccessRuleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AccessRuleDetailView(APIView):
    @permission_required('access_rules', 'read')
    def get(self, request, pk):
        try:
            rule = AccessRule.objects.get(pk=pk)
            serializer = AccessRuleSerializer(rule)
            return Response(serializer.data)
        except AccessRule.DoesNotExist:
            return Response({'error': 'Not found'}, status=404)

    @permission_required('access_rules', 'update')
    def put(self, request, pk):
        try:
            rule = AccessRule.objects.get(pk=pk)
            serializer = AccessRuleSerializer(rule, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=400)
        except AccessRule.DoesNotExist:
            return Response({'error': 'Not found'}, status=404)

    @permission_required('access_rules', 'delete')
    def delete(self, request, pk):
        try:
            rule = AccessRule.objects.get(pk=pk)
            rule.delete()
            return Response({'message': 'Deleted successfully'})
        except AccessRule.DoesNotExist:
            return Response({'error': 'Not found'}, status=404)