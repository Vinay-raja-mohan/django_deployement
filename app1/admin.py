from django.contrib import admin
from app1.models import Employee
# Register your models here.

class employee_admin(admin.ModelAdmin):
    list_display = ['emp_id','emp_name','emp_salary']
    ordering = ['emp_id']

admin.site.register(Employee,employee_admin)
