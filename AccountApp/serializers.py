from rest_framework import serializers
from .models import Specialty



class SpecialitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Specialty
        fields = '__all__'
        read_only_fields = ['created_at', 'update_at']