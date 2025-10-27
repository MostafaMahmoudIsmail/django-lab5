from django.urls import path
from .views import BookListCreateView, BookDetailView, RegisterUserView


urlpatterns = [
    path('register/', RegisterUserView.as_view()),
    path("books/",BookListCreateView.as_view()),
    path("book/<int:pk>/", BookDetailView.as_view())
]
