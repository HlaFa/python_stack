from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('',views.index),
    path('add_movie',views.movie_form),
    path('create_form',views.create_movie)
    # path('admin/', admin.site.urls),
]
