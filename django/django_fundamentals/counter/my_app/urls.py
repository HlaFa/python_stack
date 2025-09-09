from django.urls import path     
from my_app import views
urlpatterns = [
    path('', views.index),
    path('destroy_session',views.destroy_session),
    path('increment_by_two',views.increment_by_two),
    path('increment_by_form',views.increment_by_form)  
      ]