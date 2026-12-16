from django.contrib import admin
from django.urls import path, include
from .views import *
urlpatterns = [
    path("register", RegisterView.as_view(), name="RegisterView"),
    path("login/", LoginView.as_view(), name="LoginView"),
    path("logout/", LogoutApiview.as_view(), name="Logout")
]
