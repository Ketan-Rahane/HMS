from django.contrib import admin
from .models import Doctor

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('user', 'specialization', 'registration_number', 'phone', 'experience_years')
    list_filter = ('specialization', 'created_at')
    search_fields = ('user__first_name', 'user__last_name', 'specialization', 'registration_number')
