from django.urls import path, include
from . import views

urlpatterns = [
    path('library/', views.book_list, name='book_list'),
    path('add/', views.add_book, name='add_book'),
    path('edit/<int:id>/', views.edit_book, name='edit_book'),
    path('delete/<int:id>/', views.delete_book, name='delete_book'),

]