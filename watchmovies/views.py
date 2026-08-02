from django.shortcuts import render, redirect
from .form import MovieForm, ReviewForm, CategoryForm
from .models import Movie, Review, Category
# Create your views here.
from django.http import HttpResponse
from django.contrib.auth.models import User

def home(request):
    success = False
    if request.method == "POST":
            form = MovieForm(request.POST, request.FILES)

            if form.is_valid():                             
                   movie = form.save(commit=False)
                   movie.author = request.user
                   movie.save()
                   success = True
                   return redirect('home')
    else:
            form = MovieForm()
    context = {
            "MovieForm":MovieForm(),
            "ReviewForm":ReviewForm(),
            "CategoryForm":CategoryForm(),
            "success":success
        }
    return render(request, 'watchmovies/home.html', context)

def getmovie(request):
       movies = Movie.objects.all()
       context = {
              "movies":movies
       }
       return render(request, 'watchmovies/movies.html', context)