from books.models import Book, Genre, Review
from rest_framework import serializers


class GenreSerializer(serializers.ModelSerializer):
    """Сериализатор жанра."""
    class Meta:
        model = Genre
        fields = ('id', 'title', 'slug', 'description')


class BookSerializer(serializers.ModelSerializer):
    """Сериализатор книги."""
    author = serializers.SlugRelatedField(
        slug_field='username',
        read_only=True
    )

    class Meta:
        model = Book
        fields = ('id', 'author', 'title', 'description', 'genre', 'pub_date',
                  'image')


class ReviewSerializer(serializers.ModelSerializer):
    """Сериализатор отзыва."""
    author = serializers.SlugRelatedField(
        slug_field='username',
        read_only=True
    )

    class Meta:
        model = Review
        fields = ('id', 'author', 'book', 'text', 'created')
        read_only_field = ('book',)
