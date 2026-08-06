from django import forms
from .models import Movie, Review, Category, Profile

class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie

        fields = {
            "title",
            "category",
            "thumbnail",
            "description",
            "release_date",
        }

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ["review", "rating"]

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = "__all__"

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = [ "thumbnail", "bio", "favorite_genre", "country", "birthday"]
        