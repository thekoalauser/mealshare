from django.shortcuts import render, redirect
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required

meals = [
    {
        'name': 'User1 ',
        'amount':  1,
        'avaliable': 'Monday',
        'date_posted': 'April 20, 2024'
    },
    {
        'name': 'User2',
        'amount':  2,
        'avaliable': 'Tuesday - Thursday' ,
        'date_posted': 'April 21, 2024'
    },
    {
        'name': 'User3',
        'amount':  3,
        'avaliable': 'Friday',
        'date_posted': 'April 22, 2024'
    }
]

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
        'meals': meals
    }
    if request.user.is_staff:
        return render(request, 'users/admin_home.html', context)
    else:
        return render(request, 'users/regular_home.html', context)
    
@login_required
def donate_meal(request):
    return render(request, 'users/donate_meal.html')

@login_required
def request_meal(request):
    return render(request, 'users/request_meal.html')