from django.urls import path     
from my_app import views 
urlpatterns = [
    path('', views.root), 
    path('add_dojo',views.add_dojo),
    path('add_ninja',views.add_ninja),
    path("delete_dojo/<int:dojo_id>", views.delete_dojo),    ]