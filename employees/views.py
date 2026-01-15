from rest_framework import generics, permissions
from .models import Employee
from .serializers import EmployeeSerializer

class EmployeeListCreateView(generics.ListCreateAPIView):
    serializer_class = EmployeeSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        queryset = Employee.objects.all()
        dept = self.request.query_params.get('department')
        role = self.request.query_params.get('role')
        if dept:
            queryset = queryset.filter(department__iexact=dept)
        if role:
            queryset = queryset.filter(role__iexact=role)
        return queryset


class EmployeeDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    permission_classes = [permissions.IsAuthenticated]
