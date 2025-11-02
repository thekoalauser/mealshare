from django.shortcuts import render, redirect
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from mealshare.models import Donation, Request


# Create your views here.

def logout_view(request):
    logout(request)
    return redirect('mealshare-home')

@login_required
def profile(request):
    return render(request, 'users/profile.html')

@login_required
def user_dashboard(request):
    context = {
        'donations': Donation.objects.all(),
    }
    if request.user.is_staff:
        return render(request, 'users/admin_home.html', context)
    else:
        return render(request, 'users/regular_home.html', context)
    
@login_required
def donate_meal(request):
    context = {
        'donations': Donation.objects.all(),
    }
    return render(request, 'users/donate_meal.html', context)

@login_required
def request_meal(request):
    context = {
        'donations': Donation.objects.all(),
    }
    return render(request, 'users/request_meal.html', context)