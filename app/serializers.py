from rest_framework import serializers
from .models import Memory

class MemorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Memory
        fields = ['id', 'title', 'media_field', 'category', 'caption', 'created_at']

# converting python objects to json for frontend because models is in python and frontend is in js so we need to convert it to json for frontend to understand and use it.