from django.urls import path     
from my_app import views 
urlpatterns = [
    path('', views.index),
    path('create_user',views.create_user)
    ]