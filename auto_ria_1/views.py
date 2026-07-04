from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Car

# Create your views here.
def home_view(request):
    cars = Car.objects.all().order_by('-id')
    return render(request, 'auto_ria_1/home/home.html', {
        'cars': cars
    })

def profile_create_view(request):
    return render(request, 'auto_ria_1/profile/profile_create.html')

@login_required
def profile_view(request):
    return render(request, 'auto_ria_1/profile/profile.html')