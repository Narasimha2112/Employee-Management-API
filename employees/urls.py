from django.urls import path
from .views import EmployeeDetailView, EmployeeListCreateView

urlpatterns = [
    path('', EmployeeListCreateView.as_view()),
    path('<int:pk>/', EmployeeDetailView.as_view()),
]