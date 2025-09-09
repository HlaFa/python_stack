from django.urls import path     
from my_app import views 
urlpatterns = [
    path('', views.index),
    path('result',views.create_user) ]