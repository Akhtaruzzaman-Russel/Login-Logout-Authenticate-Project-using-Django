
from django.contrib import admin
from django.urls import path
from myProject.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('DashboardPage/', DashboardPage, name='DashboardPage'),
    path('LoginPage/', LoginPage, name='LoginPage'),
    path('SignUpPage/', SignUpPage, name='SignUpPage'),
    path('Logout/', Logout, name='Logout'),
]
