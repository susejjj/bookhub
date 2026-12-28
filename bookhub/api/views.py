from django.shortcuts import get_object_or_404
from books.models import Book, Genre, Review
from rest_framework import serializers
from .permissions import IsAuthorOrReadOnly
from rest_framework.permissions import IsAuthenticated
from .serializers import BookSerializer, GenreSerializer, ReviewSerializer
from rest_framework import viewsets


class GenreViewSet(viewsets.ReadOnlyModelViewSet):
    """Представление для работы с жанрами."""
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer


class BookViewSet(viewsets.ModelViewSet):
    """Представление для работы с книгами."""
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = (IsAuthenticated,
                          IsAuthorOrReadOnly)

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class ReviewViewSet(viewsets.ModelViewSet):
    """Представление для работы с отзывами на книги."""
    serializer_class = ReviewSerializer
    permission_classes = (IsAuthenticated,
                          IsAuthorOrReadOnly)

    def get_book(self):
        """Возвращает книгу по идентификатору или сообщает о его отсутствии."""
        return get_object_or_404(Book, pk=self.kwargs['book_id'])

    def get_queryset(self):
        """Возвращает отзывы на указанную книгу."""
        return Review.objects.filter(book=self.get_book())

    def perform_create(self, serializer):
        """Сохраняет отзыв с указанием автора и книги."""
        serializer.save(author=self.request.user, book=self.get_book())
