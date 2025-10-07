# movies/models.py
from django.db import models

class Movie(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    release_date = models.DateField()
    genre = models.CharField(max_length=50, default='Action')
    director = models.CharField(max_length=100, default='Unknown')
    poster_url = models.URLField(blank=True)
