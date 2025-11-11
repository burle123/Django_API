from django.contrib import admin
from .models import Company, Employee
# Register your models here.

class CompanyAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'about')
    search_fields = ('name',)

class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'position', 'company')
    list_filter = ('position', 'company')
admin.site.register(Company, CompanyAdmin)
admin.site.register(Employee, EmployeeAdmin)

