from rest_framework import serializers

from .models import *


class ActorSerializer(serializers.Serializer):
    id = serializers.IntegerField(required=False)
    name = serializers.CharField(max_length=100, required=True)
    country = serializers.CharField(max_length=100)
    gender = serializers.ChoiceField(choices=[('male', 'male'), ('female', 'female')])
    birth_date = serializers.DateField()


class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = '__all__'