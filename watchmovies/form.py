from django import forms
from .models import Movie, Review, Category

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
        fields = "__all__"

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = "__all__"
        