from django.db import transaction
from django.shortcuts import render
from .models import *
from django.http import HttpResponse
from django.db.models import Sum,Avg,Count
from django.db.models import F

# Create your views here.

def for_get(request):
    emp= Employee.objects.get(employee_name__contains="Rahul")
    
    return HttpResponse(f'emp name{emp}')

def for_filter(request):
    
    sal = Employee.objects.filter(salary__gt=10000)
     
    data=""
    for s in sal:
        data+=f'{s.employee_name}-{s.salary} <br>'
        
    return HttpResponse(data)

def for_exclude(request):
    
    sal = Employee.objects.exclude(salary__gt=60000)     
    data=""
    for s in sal:
        data+=f'{s.employee_name}-{s.salary} <br>'
        
    return HttpResponse(data)

def for_aggregate(request):
    
    total_sal=Employee.aggregate(
        sal=Avg('salary'),   
    )
    data = total_sal['sal']
    return HttpResponse(data)

def for_annotate(request):
    
    total_emp=Department.objects.annotate(
        total=Count('employees')
    )
    data=""
    for t in total_emp:
         data+=f'{t.department_name}-{t.total} <br>'
        
    return HttpResponse(data)

def for_select_related(request):
    
    dep=Employee.objects.select_related(
        "department"
    )
    
    data=""
    
    for d in dep:
        data+=f'{d.employee_name}-{d.department.department_name} <br>'
         
    return HttpResponse(data)

    
def for_annotate(request):
    
    total_emp=Department.objects.annotate(
        total=Count('employees')
    )
    data=""
    for t in total_emp:
         data+=f'{t.department_name}-{t.total} <br>'
        
    return HttpResponse(data)

def for_select_related(request):
    
    dep=Employee.objects.select_related(
        "department"
    )
    
    data=""
    
    for d in dep:
        data+=f'{d.employee_name}-{d.department.department_name} <br>'
         
    return HttpResponse(data)

    
    
from django.http import HttpResponse
from .models import Project

def for_prefetch_related(request):

    dep = Project.objects.prefetch_related('employees')

    data = ""

    for d in dep:
        data += f'{d.project_name}<br>'

        for emp in d.employees.all():
            data += f'{emp.employee_name}<br>'

    return HttpResponse(data)

# filtering with annotate(used for filtering for example.want for exact value or gretaer that that )
def for_annotate_filter(request):
    
    total_emp=Department.objects.annotate(
        total=Count('employees')
    ).filter(total__exact=1)
    data=""
    for t in total_emp:
         data+=f'{t.department_name}-{t.total} <br>'
        
    return HttpResponse(data)

#F() expressions (avoid race conditions, field-to-field math)(used to perform operation on direct data calculation database level)

def for_F_expression(request):

    Employee.objects.filter(id=1).update(salary=F('salary') + 10000)

    emp = Employee.objects.get(id=1)   
    
    return HttpResponse(f'{emp.employee_name} - {emp.salary}')


@transaction.atomic
def for_transaction_atomic(request):
    
    #employee creation
    emp_create=Employee.objects.create(
    employee_name ="Sharad",
    email = "Jaa@gmail.com",
    salary =55000,
    department_id=1
    )
    
    #address creation and assign to employee
    adr_create= Address.objects.create(
    employee = emp_create,
    city = "mumbai",
    state = "MH",
    pincode = "410922",   
    )
    
  # 3. Get projects with IDs 1 and 3
    get_projects = Project.objects.filter(
        id__in=[1, 2]
    )

    # 4. Assign employee to projects
    for project in get_projects:
        project.employees.add(emp_create)
        
    return HttpResponse("all record inserted successfully")
    
    
    






    
    