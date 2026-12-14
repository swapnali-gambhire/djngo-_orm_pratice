from django.shortcuts import render
from .models import Employee,Department,Project
from django.http import HttpResponse
from django.db.models import Sum,Avg,Count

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

    
    