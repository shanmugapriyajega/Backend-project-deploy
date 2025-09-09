from rest_framework import serializers
from .models import *
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.contrib.auth import get_user_model
User=get_user_model()
class otherdetailserializer(serializers.ModelSerializer):
    password=serializers.CharField(max_length=100)
    class Meta:
        model=otherdetails
        fields='__all__'
    def create(self,validated_data):
        password=validated_data.pop("password")
        user=otherdetails.objects.create_user(password=password,**validated_data)
        return user
class mytokenserializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token=super().get_token(user)
        return token