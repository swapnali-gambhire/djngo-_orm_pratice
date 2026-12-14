"""employee_management URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from employee import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('get/',views.for_get,name="get_merhod"),
    path('for_filter/',views.for_filter,name="for_filter"),
    path('for_exclude/',views.for_exclude,name="for_exclude"),
    path('for_aggregate/',views.for_aggregate,name="for_aggregate"),
    path('for_annotate/',views.for_annotate,name="for_annotate"),
    path('for_select_related/',views.for_select_related,name="for_select_related"),
    path('for_prefetch_related/',views.for_prefetch_related,name="for_prefetch_related"),
    path('for_annotate_filter/',views.for_annotate_filter,name="for_annotate_filter"),
    path('for_F_expression/',views.for_F_expression,name="for_F_expression"),
    path('for_transaction_atomic/',views.for_transaction_atomic,name="for_transaction_atomic"),
]

