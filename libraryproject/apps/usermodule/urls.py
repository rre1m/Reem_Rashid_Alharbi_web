from django.urls import path
from . import views_auth

urlpatterns = [
    path('register', views_auth.register, name='users.register'),
    path('login', views_auth.user_login, name='users.login'),
    path('logout', views_auth.user_logout, name='users.logout'),
]