"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    # path('home/',views.home,name='home'),
    # path('about/',views.about,name='about'),
    # path('order/',views.order,name='order'),
    # path('contact/',views.contact,name='contact'),
    # # path('student/',views.student_info,name='student'),
    # path('courses/<int:data>/',views.courses_info,name='courses'),
    # path('product_info/<int:id>/',views.product_info,name='product_info'),
    # path('student_info/<int:id>/',views.student_info,name='student_info'),
    # path('login/',views.login,name='login'),
    path('employee/',views.employee_details,name='employeedetails'),
    path('employee_list/',views.employee_list,name='employee_list'),
    path('employee_update/<int:id>/',views.employee_update,name='employee_update'),
    path('employee_delete/<int:id>/',views.employee_delete,name='employee_delete')
    


]
