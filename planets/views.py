from django.shortcuts import render
from .models import Planets
# Create your views here.

def hello(request):
    msg = "testing templates django"

    return render(request, 'base.html', {
        'msg' : msg
    })

def planets_list(request):

    planets = Planets.objects.all()

    msg = ''

    for planet in planets:
        msg += f" {planet.user} : {planet.name} |"

    msg = 'Empty' if len(planets) == 0 else msg

    return render(request, 'base.html', {
        'msg' : msg
    })


