from django.db import models

# Create your models here.

#Creating company model

class Company(models.Model):
    company_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    about = models.TextField()
    type = models.CharField(max_length=50 , choices=[('IT', 'IT'), ('Public', 'Public'), ('Private', 'Private'), ('Government', 'Government')])
    added_date = models.DateTimeField(auto_now_add=True)
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

#Employee model

class Employee(models.Model):
    employee_id = models.AutoField(primary_key=True)
    company = models.ForeignKey(Company, related_name='employees', on_delete=models.CASCADE)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    position = models.CharField(max_length=100, choices=[('Manager', 'Manager'), ('Developer', 'Developer'), ('Designer', 'Designer'), ('QA', 'QA'), ('HR', 'HR')])
    hired_date = models.DateField()
    active = models.BooleanField(default=True)

