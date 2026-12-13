from django.db import models
from decimal import Decimal
from django.core.validators import MinValueValidator,MaxValueValidator
from django.contrib.auth.models import User


class Movies(models.Model):
    Name = models.CharField(max_length = 100)
    Poster = models.ImageField(upload_to = "posters/", blank = True, null = True)
    Description = models.TextField()
    Release_date = models.DateField()
    Actors = models.TextField()
    Rating = models.DecimalField(max_digits = 3, decimal_places = 1,validators =[MinValueValidator(Decimal(0.0)),MaxValueValidator(Decimal(10.0))],default = 0.0)
    Category = models.CharField(max_length = 100)
    Trailer_link = models.URLField(max_length = 200)
    created_at = models.DateTimeField(auto_now_add = True, null = True)
    added_by = models.ForeignKey(User, on_delete=models.CASCADE, null = True)

    def __str__(self):
        return self.Name

class Reviews(models.Model):
    User = models.ForeignKey(User , on_delete = models.CASCADE)
    Movie = models.ForeignKey(Movies , on_delete = models .CASCADE,related_name = "reviews")
    Review = models.TextField()
    created_at = models.DateTimeField(auto_now_add = True, null = True)
    updated_at = models.DateTimeField(auto_now_add = True, null = True)

     
    def __str__(self):
        return f" {self.User.username} made a review for {self.Movie.Name}"