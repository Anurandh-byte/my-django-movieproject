from django.urls import path
from .views import MovieListAPI

urlpatterns = [
    path('api/', MovieListAPI.as_view(), name='movie-list-api'),
]
