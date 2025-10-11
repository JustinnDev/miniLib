from django.shortcuts import render
from .models import UserProfile
from django.contrib.auth.decorators import login_required

@login_required
def profile(request):

    UserProfile.objects.filter(user = request.user)
    
    return render(request, 'profile.html')
