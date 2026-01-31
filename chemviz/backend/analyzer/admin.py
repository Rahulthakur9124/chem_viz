from django.contrib import admin
from .models import DatasetHistory


@admin.register(DatasetHistory)
class DatasetHistoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'uploaded_at', 'total_equipment', 
                    'avg_flowrate', 'avg_pressure', 'avg_temperature']
    list_filter = ['uploaded_at']
    search_fields = ['name']
