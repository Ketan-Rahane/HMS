from django.contrib import admin
from .models import Department

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'head_of_department', 'phone', 'location')
    list_filter = ('created_at',)
    search_fields = ('name', 'head_of_department', 'location')
