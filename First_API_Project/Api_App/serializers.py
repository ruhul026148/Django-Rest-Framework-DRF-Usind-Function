from rest_framework import serializers
from Api_App.models import *


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model=StudentModel
        fields='__all__'