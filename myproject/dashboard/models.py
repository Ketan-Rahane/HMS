from django.db import models

class DashboardStats(models.Model):
    total_patients = models.IntegerField(default=0)
    total_doctors = models.IntegerField(default=0)
    total_appointments = models.IntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "Dashboard Statistics"
