from rest_framework import serializers
from .models import User
from django.contrib.auth import authenticate


#class to create User
class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['email','username','password','user_type']
        extra={'password':{'write_only':True}}

    def create_user(self,validated_data):
        user=User.objects.create_user(**validated_data)
        return user
#Login User  who existing 
class LoginSerializer(serializers.Serializer):
    email=serializers.EmailField()
    password=serializers.CharField()
#check if user is valid or not
    def validate_user(self,data):
        user=authenticate(username=data['email'],password=data['password'])
        if user is None:
            raise serializers.ValidationError("Invalid User Credentials")
        return user
        
    