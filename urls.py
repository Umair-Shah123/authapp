from django.urls import path
from .views import RegisterView,LoginView

urlpatterns=[
        path('register/',RegisterView.as_view(),name='Register_view'),
        path('login/',LoginView.as_view(),name='Login_view'),
        
        ]