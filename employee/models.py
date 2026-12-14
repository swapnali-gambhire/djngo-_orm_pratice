
from django.db import models


# Model 1: Department
class Department(models.Model):
    department_name = models.CharField(max_length=100)
    department_code = models.CharField(max_length=20, unique=True)
    location = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.department_name


# Model 2: Employee
class Employee(models.Model):
    employee_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name='employees'
    )

    def __str__(self):
        return self.employee_name


# Model 3: Address
class Address(models.Model):
    employee = models.OneToOneField(
        Employee,
        on_delete=models.CASCADE,
        related_name='address'
    )
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)

    def __str__(self):
        return self.city


# Model 4: Project
class Project(models.Model):
    project_name = models.CharField(max_length=100)
    project_code = models.CharField(max_length=20, unique=True)
    start_date = models.DateField()
    employees = models.ManyToManyField(
        Employee,
        related_name='projects'
    )

    def __str__(self):
        return self.project_name
