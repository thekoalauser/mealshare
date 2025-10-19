from django.shortcuts import render, redirect
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required


# Create your views here.

def logout_view(request):
    logout(request)
    return redirect('mealshare-home')

def profile(request):
    return render(request, 'users/profile.html')

@login_required
def user_dashboard(request):
    if request.user.is_staff:
        return render(request, 'users/admin_home.html')
    else:
        return render(request, 'users/regular_home.html')