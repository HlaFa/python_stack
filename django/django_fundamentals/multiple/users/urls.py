
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),               # root "/" -> users_app index
    path('register/', views.register),   # /register
    path('login/', views.login),         # /login
    path('users/new/', views.register),  # /users/new (same as register)
    path('users/', views.users_list),    # /users
]
