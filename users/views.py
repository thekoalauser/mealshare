from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from mealshare.models import Donation, Request, Meal, Restaurant
from django.contrib import messages
from .forms import ProfileImageForm
from .models import CustomUser

# Create your views here.

def logout_view(request):
    logout(request)
    return redirect('mealshare-home')

# @login_required
# def profile(request):
#     return render(request, 'users/profile.html')

@login_required
def profile(request):
    form = ProfileImageForm(instance=request.user)
    return render(request, 'users/profile.html', {"form": form})

@login_required
def upload_profile_photo(request):
    if request.method == "POST":
        form = ProfileImageForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile photo updated successfully!")
        else:
            messages.error(request, "There was a problem with your upload.")
    return redirect("profile")

@login_required
def user_dashboard(request):
    context = {
        'donations': Donation.objects.all(),
        'requests': Request.objects.all(),
        'meals': Meal.objects.all(),
        'restaurants': Restaurant.objects.all(),

    }
    if request.user.is_staff:
        return render(request, 'users/admin_home.html', context)
    else:
        if request.method == "POST" and "donate" in request.POST:
          num_donations = Donation.objects.filter(user=request.user).count()
          if num_donations >= 2:
              messages.error(request, "You already have 2 donations. You cannot donate more.")
          else:
              Donation.objects.create(user=request.user)
              messages.success(request, "Donation created!")
          return redirect("dashboard")
        
        return render(request, 'users/regular_home.html', context)

@login_required
def select_restaurant(request):
    context = {
        'donations': Donation.objects.all(),
        'requests': Request.objects.all(),
        'meals': Meal.objects.all(),
        'restaurants': Restaurant.objects.all(),
    }
    if request.method == "POST":
        restaurant_id = request.POST.get("restaurant")
        return redirect("select-meal", restaurant_id=restaurant_id)
    
    return render(request, 'users/select_restaurant.html', context)

@login_required
def select_meal(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    meals = Meal.objects.filter(restaurant=restaurant)

    if request.method == "POST":
        num_requests = Request.objects.filter(user=request.user).count()
        if num_requests >= 1:
            from django.contrib import messages
            messages.error(request, "You already have a meal request. You cannot create another.")
            return redirect("dashboard")
        
        meal_id = request.POST.get("meal")
        meal_obj = get_object_or_404(Meal, id=meal_id)

        Request.objects.create(
            user=request.user,
            restaurant=restaurant,
            meal=meal_obj
        )
        return redirect("dashboard")

    return render(request, "users/select_meal.html", {"restaurant": restaurant, "meals": meals})


