from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from .models import Employee

class EmployeeTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='test', password='pass123')
        token = self.client.post('/api/token/', {'username':'test','password':'pass123'}).data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')

    def test_create_employee(self):
        res = self.client.post('/api/employees/', {
            'name':'John', 'email':'john@mail.com'
        })
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)

    def test_duplicate_email(self):
        Employee.objects.create(name="A", email="a@mail.com")
        res = self.client.post('/api/employees/', {
            'name':'A2', 'email':'a@mail.com'
        })
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)
