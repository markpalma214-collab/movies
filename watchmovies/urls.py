from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("movies", views.getmovie, name="movies"),
    path("updatemovies/<int:pk>", views.updatemovie, name="updatemovies"),
    path("deletemovies/<int:pk>", views.deletemovie, name="deletemovies"),
    path("register", views.register, name="register"),
    path("logout", views.logout, name="logout"),
    path("login", views.login_user, name="login"),
    path("comment/<int:pk>", views.comments, name="comment"),
    path("profile", views.profile, name="profile"),
    path("profileview", views.profileview, name="profileview"),




]