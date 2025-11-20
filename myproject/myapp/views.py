from django.shortcuts import render,redirect,get_object_or_404
from django.db.models.functions import Lower
from django.http import HttpResponse
from .forms import EmployeeForm
from .models import emplyoeedetails
from django.db.models import Sum, Avg 
from django.db.models import Q
from django.contrib import messages

# # Create your views here.
# def home(request):
#     # return HttpResponse("Hello Django")
#     return render(request,'home.html')
# def about(request):
#     return render(request,'about.html')
# def order(request):
#     return render(request,'empty.html')
# def contact(request):
#     return render(request,'contact.html')

# def student_info(request):
#     student={'name':'gokul', 'roll':1,'course':'python full stack'}
#     return render(request,'student.html',{'student':student})

# def courses_info(request,data):
#     courses=['python','Django','Flask','HTML']
#     mark=data
#     return render(request,'student.html',{'courses':courses,'mark':mark})

# def product_info(request,id):
#     product_info=[

#      {"id": 1, "price": 55000, "brand": "Dell"},
#      {"id": 2, "price": 25000, "brand": "Samsung"},
#      {"id": 3, "price": 1500, "brand": "Boat"}
#     ]
  
#     result=next((i for i in product_info if i["id"]==id),"data not found")
#     return render(request,'productinfo.html',{'product_info':result})


# def student_info(request,id):
#     student_info=[

#      {"rollno": 1, "grade": "A", "mark": 90},
#      {"rollno": 2, "grade": "B", "mark": 75},
#      {"rollno": 3, "grade": "C", "mark": 60}
#     ]

#     result=next((i for i in student_info if i["rollno"]==id),"data not found")
#     return render(request,'student_info.html',{'student_info':result})

# def login(request):
#     if request.method=='POST':
#         username=request.POST.get('username')
#         password=request.POST.get('password')
#         return render(request,'login.html',{'username':username,'password':password})
#     else:
#         return render(request,'login.html')
       

# def employee_details(request):
#     if request.method=='POST':
#         getname=request.POST.get('name')
#         getemail=request.POST.get('email')
#         getage=request.POST.get('age')
#         getdepartment=request.POST.get('department')
#         emplyoeedetails.objects.create(name=getname,email=getemail,age=getage,department=getdepartment)
#         return HttpResponse("Database created")
#     else:
#         return render(request,'employee.html')   





def employee_details(request):

    if request.method=='POST':
        form=EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request,'employee.html',{'form':form})
       
    else:
        form=EmployeeForm()
        return render(request,'employee.html',{'form':form})
    


 
def employee_list(request):
    # employee=emplyoeedetails.objects.all()
    # employee=emplyoeedetails.objects.get(id=1)
    # employee=emplyoeedetails.objects.filter(name='gokul')   
    # employee=emplyoeedetails.objects.filter(age__gt=25) 
    # employee=emplyoeedetails.objects.exclude(name='gokul')
    # employee=emplyoeedetails.objects.get(id=3)
    # employee.name='jaya'
    # employee.save()
    # employee=emplyoeedetails.objects.all().order_by('name')    
    # employee=emplyoeedetails.objects.all().order_by('-name')    
    # employee=emplyoeedetails.objects.all()[:2]
    # employee=emplyoeedetails.objects.filter(name="gokul").exists()
    # employee=emplyoeedetails.objects.count()
    # employee=emplyoeedetails.objects.aggregate(Avg('age'))
    # employee=emplyoeedetails.objects.aggregate(Sum('age'))
    # employee=emplyoeedetails.objects.values('department').distinct()    
    # employee=emplyoeedetails.objects.values('department','age')
    # employee=emplyoeedetails.objects.all()

    search=request.GET.get('search','')
    
    if search:
        employee=emplyoeedetails.objects.filter(Q(name__icontains=search) | Q(email__icontains=search))        
       
    department=request.GET.get('department','')
    
    if department:                  
        employee=emplyoeedetails.objects.filter(department__icontains=department)

    orderby=request.GET.get('orderby','')
    
    if orderby: 
        employee=emplyoeedetails.objects.all().order_by(orderby)
    else:
        employee=emplyoeedetails.objects.all().order_by(Lower('name'))    

    return render(request,'employeelist.html',{'employee':employee})

def employee_update(request,id):
    employee=get_object_or_404(emplyoeedetails,id=id)
    if request.method=='POST':
        form=EmployeeForm(request.POST,instance=employee)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form=EmployeeForm(instance=employee)
        return render(request,'employee.html',{'form':form})
    
def employee_delete(request,id):
    
    employee=get_object_or_404(emplyoeedetails,id=id)
    if request.method=='POST':
        employee.delete()
        messages.success(request,'Employee deleted successfully')
        return redirect('employee_list')
    return render(request,'employee_delete.html',{'employee':employee})    
