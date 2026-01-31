from rest_framework import serializers
from .models import DatasetHistory


class DatasetHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = DatasetHistory
        fields = ['id', 'name', 'uploaded_at', 'total_equipment', 
                  'avg_flowrate', 'avg_pressure', 'avg_temperature']
