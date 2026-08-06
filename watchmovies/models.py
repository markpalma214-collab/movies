from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    genre = models.CharField(max_length=100)

    def __str__(self):
        return self.genre


class Movie(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)

    title = models.CharField(max_length=200)

    category = models.ManyToManyField(Category)

    thumbnail = models.ImageField(upload_to="thumbnails/")

    description = models.TextField()

    release_date = models.PositiveIntegerField()

    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class Review(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    review = models.TextField()

    rating = models.DecimalField(max_digits=3, decimal_places=1)

    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.movie.title}"

class Profile(models.Model):
    user = models.OneToOneField(User,  on_delete=models.CASCADE)
    thumbnail = models.ImageField(upload_to="profiles/", default="default.jpg")
    bio = models.TextField(blank=True)

    favorite_genre = models.CharField(max_length=100, blank=True)

    country = models.CharField(max_length=100, blank=True)

    birthday = models.DateField(null=True, blank=True)

    created = models.DateTimeField(auto_now_add=True)