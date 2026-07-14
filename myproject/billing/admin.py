from django.contrib import admin
from .models import Bill

@admin.register(Bill)
class BillAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'total_amount', 'paid_amount', 'status', 'bill_date')
    list_filter = ('status', 'bill_date')
    search_fields = ('patient__name', 'description')
