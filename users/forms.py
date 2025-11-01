from django.contrib.auth.forms import UserCreationForm
from .models import UserProfile
from django import forms 

class UserRegisterForm(UserCreationForm):
    class meta :
        model = UserProfile
        fields = ['username' , 'email']

class UserLoginForm(forms.ModelForm):
    username = forms.CharField(max_length=20, required=True)
    password = forms.PasswordInput()

    class meta:
        model = UserProfile
        fields = ['username' , 'password']