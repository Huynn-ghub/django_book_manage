
from django.urls import path
from books import views
from books.view_books import books, book_detail

urlpatterns = [
    path('home', views.home, name='home'),
    path('books/', books, name='books'),
    path('books/<int:id>/', book_detail, name='book-detail'),
]
