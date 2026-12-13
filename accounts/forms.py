from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import  Movies, Reviews

class UserRegistrationForm(UserCreationForm):
    First_name = forms.CharField(max_length=30, required=True, label="First name")
    Last_name = forms.CharField(max_length=30, required=True, label="Last name")
    Email = forms.EmailField(required=True, label="Email")

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ["First_name", "Last_name", "username", "Email", "password1", "password2"]
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].help_text = ''

class Add_movies(forms.ModelForm):
    class Meta:
        model = Movies
        fields = ["Name","Poster","Description","Release_date","Actors","Rating","Category","Trailer_link"]
        widgets = {
            "Release_date": forms.DateInput(attrs={"type": "date"}),
        }


class Add_reviews(forms.ModelForm):
    class Meta:
        model = Reviews
        fields = ["Review"]