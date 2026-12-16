from rest_framework import serializers
from .models import Custom_User
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth import authenticate

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only = True, validators = [validate_password])
    class Meta:
        model = Custom_User
        fields = ['username', "password"]
    def create(self, validated_data):
        user = Custom_User.objects.create_user(username=validated_data['username'], password=validated_data['password'])
        return user
    def validate(self, data):
        if Custom_User.objects.filter(username = data['username']).exists():
            raise serializers.ValidationError("user is alredy exists")
        return data



class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()
    def validate(self, data):
        user = authenticate(username = data['username'], password = data['password'])
        if not user:
            raise serializers.ValidationError("all enters are wrong")
        data['user'] = user
        return data