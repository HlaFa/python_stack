from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),                      # /blogs
    path('new/', views.new),                    # /blogs/new
    path('create/', views.create),              # /blogs/create
    path('<int:number>/', views.show),          # /blogs/5
    path('<int:number>/edit/', views.edit),     # /blogs/5/edit
    path('<int:number>/delete/', views.destroy) # /blogs/5/delete
]
