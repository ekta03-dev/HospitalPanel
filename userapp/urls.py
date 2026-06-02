from django.contrib import admin
from django.urls import path, include
from userapp import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()

urlpatterns = [
    path('generate-code/', views.generate_code, name='generate-code'),
    path('login/', views.LoginView.as_view(), name='login'),
]

urlpatterns += router.urls