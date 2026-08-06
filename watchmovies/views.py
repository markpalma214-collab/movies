from django.shortcuts import render, redirect,get_object_or_404
from .form import MovieForm, ReviewForm, CategoryForm, ProfileForm
from .models import Movie, Review, Category, Profile
# Create your views here.
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, authenticate
from django.contrib.auth import logout as auth_logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.core.paginator import Paginator



@login_required(login_url='login')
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
    q = request.GET.get("q")
    movies = Movie.objects.all()

    if q:
        if q.isdigit():
            movies = movies.filter(
                Q(title__icontains=q) |
                Q(category__genre__icontains=q) |
                Q(release_date=int(q))
            ).distinct()
        else:
            movies = movies.filter(
                Q(title__icontains=q) |
                Q(category__genre__icontains=q)
            ).distinct()
    paginator = Paginator(movies, 2)
    page = request.GET.get("page")
    page_object = paginator.get_page(page)
    


    context = {
        "movies": movies,
        "page_object":page_object,
    }

    return render(request, "watchmovies/movies.html", context)

def updatemovie(request, pk):
       movie = get_object_or_404(Movie, pk=pk) # we need this to get the url
       if request.method == "POST":
              form = MovieForm(request.POST, request.FILES, instance=movie)
              if form.is_valid():
                     form.save()
                     messages.success(request, "updated successfully")
                     return redirect('movies')
       else:
              form = MovieForm(instance=movie)
       return render(request, 'watchmovies/movieupdate.html', {'form':form})
       
              

def deletemovie(request, pk):
       movieint = Movie.objects.get(id=pk)
       if request.method == "POST":
              movieint.delete()
              return redirect('movies')
       context = {
              "movieint":movieint
       }
       return render(request, 'watchmovies/deletemovie.html', context)

def register(request):
       page = 'register'
       
       if request.method == "POST":
              
              form = UserCreationForm(request.POST)
              if form.is_valid():
                     user = form.save(commit=False)
                     user.username = user.username.lower()
                     user.save()
                     login(request, user)
                     messages.success(request, 'User successfully created!')
                     return redirect('home')
              else:
                     messages.error(request, 'User creation failed.')
        
       else:
                    
                    form = UserCreationForm()
       context = {
              
              "registerform":form,
              "page":page
        }
       return render(request, 'watchmovies/loginregister.html', context)

def logout(request):
       auth_logout(request)
       messages.success(request, "You have been logged out")
       return redirect('home')
def login_user(request):
       page = 'login'
       if request.method == "POST":
              username = request.POST["username"]
              password = request.POST["password"]
              user = authenticate(request,
                                  username=username,
                                  password=password
                                  )
              
              if user is not None:
                     login(request, user)
                     messages.success(request, "Congrats you have successfuly logged in!")
                     return redirect('home')
              else:
                     messages.error(request, "Wrong username or password, please try again.")

       context = {"page":page}
       return render(request, 'watchmovies/loginregister.html', context)

def comments(request, pk):
       movie = get_object_or_404(Movie, pk=pk)
       review = ReviewForm()
       reviews = Review.objects.filter(movie=movie)
       if request.method == "POST":
              form = ReviewForm(request.POST)
              if form.is_valid():
                     review = form.save(commit=False)
                     review.user = request.user
                     review.movie = movie # movie from the url
                     review.save()
                     return redirect("comment", pk=movie.pk)
       context = {
              "movie":movie,
              "review":review,
              "reviews":reviews
       }
       return render(request, 'watchmovies/comments.html', context)

@login_required
def profile(request):


       profile, created = Profile.objects.get_or_create(user=request.user)

       if request.method == "POST":


              form = ProfileForm(
              request.POST,
              request.FILES,
              instance=profile
              )

              if form.is_valid():                   
                     form.save()
              messages.success(request, "Profile updated!")
              return redirect("profile")

       else:
              form = ProfileForm(instance=profile)

       context = {
              "form": form
       }

       return render(request, "watchmovies/profile.html", context)


def profileview(request):
    profile = request.user.profile

    context = {
        "profile": profile
    }

    return render(request, "watchmovies/viewprofile.html", context)

