from django.shortcuts import render,redirect
from app1.models import Employee
from app1.form import employee_form
# Create your views here.

def new_employee(request):
  data = Employee.objects.all()
  form = employee_form()
  if request.method == 'POST':
    form = employee_form(request.POST)
    if form.is_valid():
      form.save()
      return redirect('/')
  
  context = {'form':form,'data':data}
  return render(request,'./app1_template/home.html',context)

