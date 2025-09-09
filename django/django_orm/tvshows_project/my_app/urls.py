from django.urls import path
from my_app import views
urlpatterns = [
    path('', views.root), 
    path('shows',views.index,name='show_list'),
    path('shows/new',views.new,name='show_new'),
    path('shows/create',views.create,name="show_create"),
    path('shows/<int:id>', views.show, name='show_detail'), 
    path('shows/<int:id>/edit', views.edit, name='show_edit'),    
    path('shows/<int:id>/update', views.update, name='show_update'), 
    path('shows/<int:id>/destroy', views.destroy, name='show_destroy'),
 ]
