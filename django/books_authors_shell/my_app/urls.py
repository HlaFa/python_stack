from django.urls import path
from my_app import views
urlpatterns = [
    path('', views.index, name="index"),
    path('add_book/', views.add_book, name="add_book"), 
    path('books/<int:book_id>/', views.view_book, name="view_book"),
    path('books/<int:book_id>/add_author/', views.add_author_to_book, name="add_author_to_book"),

    path('authors/', views.authors, name="authors"),
    path('add_author/', views.add_author, name="add_author"),
    path('authors/<int:author_id>/', views.view_author, name="view_author"),
    path('authors/<int:author_id>/add_book/', views.add_book_to_author, name="add_book_to_author"),
]