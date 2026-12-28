from django.db import models
from django.contrib.auth import get_user_model


User = get_user_model()


class Genre(models.Model):
    """Жанр книги."""
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()

    def __str__(self):
        return self.title


class Book(models.Model):
    """Информация о книге в публикации пользователя."""
    author = models.ForeignKey(User,
                               on_delete=models.CASCADE,
                               related_name='books')
    title = models.CharField(max_length=200)
    description = models.TextField()
    genre = models.ForeignKey(Genre,
                              related_name='books',
                              blank=False,
                              null=True,
                              on_delete=models.SET_NULL)
    pub_date = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to='books/', blank=True, null=True)

    def __str__(self):
        return self.title


class Review(models.Model):
    """Отзыв пользователя на книгу."""
    author = models.ForeignKey(User,
                               on_delete=models.CASCADE,
                               related_name='review')
    book = models.ForeignKey(Book,
                             on_delete=models.CASCADE,
                             related_name='review')
    text = models.TextField()
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.text
