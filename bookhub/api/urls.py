from .views import GenreViewSet, BookViewSet, ReviewViewSet
from rest_framework.routers import DefaultRouter
from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token


router = DefaultRouter()

router.register('genres', GenreViewSet, basename='genres')
router.register('books', BookViewSet, basename='books')
router.register(r'books/(?P<book_id>\d+)/reviews',
                ReviewViewSet,
                basename='reviews')

urlpatterns = [
    path('api-token-auth/', obtain_auth_token)
]
urlpatterns += router.urls
