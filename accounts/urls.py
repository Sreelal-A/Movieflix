from django.urls import path
from . import views

urlpatterns =[
    path("home/",views.Fetch_movies,name="home"),
    path("register/",views.user_registration,name="user_registration"),
    path("",views.user_login,name="user_login"),

    path("add_movie/",views.add_movies,name="add_movie"),
    path("edit_movie/<int:id>/",views.edit_movies,name="edit_movie"),
    path("delete_movie/<int:id>/",views.delete_movies,name="delete_movie"),

    path("fetch_review/<int:id>/",views.fetch_reviews,name="fetch_review"),
    path("edit_review/<int:id>/",views.edit_review,name="edit_review"),
    path("delete_review/<int:id>/",views.delete_review,name="delete_review"),
]