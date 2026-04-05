from django.shortcuts import render
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import RegisterSerializer,LoginSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.permissions import AllowAny,IsAuthenticated
from google.oauth2 import id_token
from google.auth.transport import requests
from django.conf import settings
from .models import User

# Create your views here.
class RegisterView(APIView):
    permission_classes=[AllowAny]
    def post(self,request):
        user_register=RegisterSerializer(data=request.data)
        if user_register.is_valid():
            user= user_register.save()
            return Response({'message':'User Created Successfully'},status=201)
        return Response(user_register.errors,status=400)

class LoginView(APIView):
    permission_classes=[AllowAny]
    def post(self,request):
        user_login=LoginSerializer(data=request.data)
      
        if user_login.is_valid():
            user= user_login.validated_data
            generate=RefreshToken.for_user(user)
            return Response({
                "email":user.email,
                "tokens":{
                    'access':str(generate.access_token),
                    'refresh':str(generate),
                    "user_type":user.user_type

                }
            })
        return Response(user_login.errors, status=400)
class ProfileView(APIView):
    permission_classes=[IsAuthenticated]

    def get(self,request):
        return Response({
            'email':request.user.email,
            "type":request.user.user_type
        })
class Googleloginview(APIView):
    permission_classes=[AllowAny]
    def post(self,request):
        token=request.data.get('token')

        try:
           idinfo=id_token.verify_oauth2_token(
               token,
               requests.Request(),
               settings.GOOGLE_CLIENT_ID
           )
           email=idinfo['email']
           name=idinfo.get('name','')
           google_id=idinfo['sub']
           user,created=User.objects.get_or_create(
               email=email,
               defaults={
                   "username":name,
                   "google_id":google_id
               }
           )
           refresh = RefreshToken.for_user(user)
           return Response({
               "email":user.email,
                "tokens":{
                    'access':str(refresh.access_token),
                    'refresh':str(refresh),
                    "user_type":user.user_type
                }
           })
        except Exception as e:
            return Response({"error":str(e)},status=400)

           