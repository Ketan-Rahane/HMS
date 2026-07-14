from django.contrib import admin
from .models import Medicine

@admin.register(Medicine)
class MedicineAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'stock', 'manufacturer', 'expiry_date')
    list_filter = ('manufacturer', 'expiry_date')
    search_fields = ('name', 'manufacturer')
