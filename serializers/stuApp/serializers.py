#no se si morir o seguir sufriendo #
from rest_framework import serializers

from stuApp.models import Student


class studentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'
        # fields = ['id']
