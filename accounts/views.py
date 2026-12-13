from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .models import  Movies, Reviews
from .forms import Add_movies, Add_reviews, UserRegistrationForm



def user_registration(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("user_login")
    else:
        form = UserRegistrationForm()
    return render(request,"User_registration.html",{"form":form})

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request,data = request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            return redirect("home")
    else:
        form = AuthenticationForm()
    return render(request,"User_login.html",{"form":form})

@login_required
def add_movies(request):
    if request.method == 'POST':
        form = Add_movies(request.POST, request.FILES)
        if form.is_valid():
            movie = form.save(commit = False)
            movie.added_by = request.user
            movie.save()
            return redirect("home")
    else:
        form = Add_movies()
    return render(request,"Add_movies.html",{"form":form})

@login_required
def Fetch_movies(request):
    movies = Movies.objects.all()
    query = request.GET.get("q")
    if query:
        movies = movies.filter(Name__icontains = query)
    return render(request,"home.html",{"movies":movies})


def edit_movies(request,id):
    movie = get_object_or_404(Movies,id = id)
    if request.method == 'POST':
        form = Add_movies(request.POST, request.FILES, instance = movie)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = Add_movies(instance = movie)
    return render(request,"edit_movie.html",{"form":form,"movie":movie})


def delete_movies(request,id):
    movie = get_object_or_404(Movies,id = id)
    if request.method == 'POST':
        movie.delete()
        return redirect("home")
    return render(request,"movie_delete.html",{"movie":movie})

@login_required
def fetch_reviews(request,id):
    movie = get_object_or_404(Movies,id = id)
    review = Reviews.objects.all().order_by("created_at")
    if request.method == "POST":
        form = Add_reviews(request.POST)
        if form.is_valid():
            review = form.save(commit = False)
            review.User = request.user
            review.Movie = movie
            review.save()
            return redirect("fetch_review",id=movie.id)
    else:
        form = Add_reviews()
    return render(request,"Fetch_reviews.html",{"movie":movie,"reviews":review,"form":form})


def edit_review(request,id):
    review = get_object_or_404(Reviews, id = id)
    if request.method == 'POST':
        form = Add_reviews(request.POST, instance = review)
        if form.is_valid():
            form.save()
            return redirect("fetch_review", id = review.Movie.id )
    else:
        form = Add_reviews(instance = review)
    return render(request,"Edit_review.html",{"review":review,"form":form})


def delete_review(request,id):
    review = get_object_or_404(Reviews,id = id)
    movie_id = review.Movie.id
    if request.method == 'POST':
        review.delete()
        return redirect("fetch_review", id = movie_id )
    return render(request,"conform_delete.html",{"review":review})