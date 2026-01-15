from django.db import models

# Create your models here.

class Employee(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=100, blank=True, null=True)
    role = models.CharField(max_length=100, blank=True, null=True)
    joined_date = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return self.name    