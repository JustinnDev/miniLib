from django.shortcuts import render, redirect
from .models import UserProfile
from django.contrib.auth.decorators import login_required
from .forms import UserRegisterForm, UserLoginForm
from django.contrib import messages
from django.contrib.auth import logout, authenticate,login

@login_required
def profile(request):

    UserProfile.objects.filter(user = request.user)
    
    return render(request, 'profile.html')


def register(request):

    if request.method == 'GET':
        return render(request, 'login.html', {
            'form' : UserRegisterForm
        })
    
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
       
        if form.is_valid():
           form.save()
           messages.success(request ,"Usuario Creado Exitosamente")
           return redirect('users:profile')

        messages.error(request ,form.errors)

    return redirect('users:profile')

def login(request):

    if request.method == 'POST':
        form = UserLoginForm(request.POST)

        if form.is_valid():
            user = authenticate(form)
            if user:
                login(request, user)
                messages.success(f"Bienvenido {user.username}")
                return redirect('users:profile')

    print(f"--------------------------------{request.method}")

    return render(request, 'login.html' , {
        'form' : UserLoginForm
    })


def set_logout(request):
    logout(request)