from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.http import HttpResponseNotAllowed
from django.db.models import Q

from mealshare.models import Donation, Request, Meal, Restaurant
from .forms import ProfileImageForm
from .models import CustomUser


#admin required function
def admin_required(view_func):
    return user_passes_test(
        lambda u: u.is_authenticated and u.is_staff
    )(view_func)

def logout_view(request):
    logout(request)
    return redirect('mealshare-home')


@login_required
def profile(request):
    """
    Full profile edit:
    - nickname/handle
    - first/last name
    - bio
    - sustainability interests
    - profile image
    """
    if request.method == "POST":
        form = ProfileImageForm(
            request.POST,
            request.FILES,
            instance=request.user,
            user=request.user,
        )
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully!")
            return redirect("profile")
        else:
            messages.error(request, "There was a problem updating your profile.")
    else:
        form = ProfileImageForm(instance=request.user, user = request.user)

    return render(request, 'users/profile.html', {"form": form})


@login_required
def upload_profile_photo(request):
    """
    Backwards-compatibility endpoint:
    If some existing template or JS posts only an image here,
    we reuse the same form and redirect back to /profile/.
    """
    if request.method == "POST":
        form = ProfileImageForm(
            request.POST,
            request.FILES,
            instance=request.user,
        )
        if form.is_valid():
            form.save()
            messages.success(request, "Profile photo updated successfully!")
        else:
            messages.error(request, "There was a problem with your upload.")
    return redirect("profile")

@login_required
def delete_profile(request):
    """
    Deletes the currently logged-in user's account.
    POST only. Logs the user out, deletes the CustomUser, then
    redirects to the home page.
    """
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])

    user = request.user
    display_name = user.display_name

    logout(request)
    user.delete()

    messages.success(request, f"Account for {display_name} has been deleted.")
    return redirect("mealshare-home")


@login_required
def user_dashboard(request):

    #if user is suspended, route them to suspended page
    if request.user.is_suspended and not request.user.is_staff:
        return render(request, "users/suspended.html")

    # Handle onboarding completion first
    if request.method == "POST" and "complete_onboarding" in request.POST:
        request.user.onboarding_complete = True
        request.user.save(update_fields=["onboarding_complete"])
        messages.success(request, "You are all set to use MealShare.")
        return redirect("dashboard")

    # base querysets
    donations_qs = Donation.objects.select_related("user")
    requests_qs = Request.objects.select_related("user")


    kind = request.GET.get("kind", "all")  # "all", "donations", "requests"
    q = request.GET.get("q", "").strip()

    # search by user (nickname / first / last / username)
    if q:
        user_filter = (
            Q(user__nickname__icontains=q) |
            Q(user__first_name__icontains=q) |
            Q(user__last_name__icontains=q) |
            Q(user__username__icontains=q)
        )
        donations_qs = donations_qs.filter(user_filter)
        requests_qs = requests_qs.filter(user_filter)

    # type filter (donations vs requests)
    if kind == "donations":
        requests_qs = requests_qs.none()
    elif kind == "requests":
        donations_qs = donations_qs.none()
    # if "all", show both

    show_onboarding = not request.user.onboarding_complete

    context = {
        "donations": donations_qs,
        "requests": requests_qs,
        "filter_kind": kind,
        "search_query": q,
        "show_onboarding": show_onboarding,
        "user_id": request.user.id
    }

    if request.user.is_staff:
        return render(request, "users/admin_home.html", context)
    else:
        if request.method == "POST" and "donate" in request.POST:
            num_donations = Donation.objects.filter(user=request.user).count()
            if num_donations >= 2:
                messages.error(request, "You already have 2 donations. You cannot donate more.")
            else:
                Donation.objects.create(user=request.user)
                messages.success(request, "Donation created!")
            return redirect("dashboard")

        return render(request, "users/regular_home.html", context)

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
            messages.error(request, "You already have a meal request. You cannot create another.")
            return redirect("dashboard")

        meal_id = request.POST.get("meal")
        meal_obj = get_object_or_404(Meal, id=meal_id)

        image = request.FILES.get("image")

        Request.objects.create(
            user=request.user,
            restaurant=restaurant,
            meal=meal_obj,
            image=image,
        )
        return redirect("dashboard")

    return render(request, "users/select_meal.html", {"restaurant": restaurant, "meals": meals})


@login_required
def pair_request(request, request_id):
    req = get_object_or_404(Request, id=request_id)

    if req.user == request.user:
        messages.error(request, "You cannot pair with your own request.")
        return redirect("dashboard")

    if req.paired or req.pending:
        messages.error(request, "This request is already paired or pending.")
        return redirect("dashboard")

    # Find an available donation for the current user
    donation = Donation.objects.filter(user=request.user, paired=False, pending=False).first()
    if not donation:
        messages.error(request, "You do not have any available donations.")
        return redirect("dashboard")

    # Set pending state and link objects
    req.initiator = request.user
    donation.initiator = request.user
    donation.pending = True
    donation.request = req
    req.pending = True
    req.donation = donation

    donation.save()
    req.save()

    messages.success(request, "Pair request sent. Waiting for confirmation.")
    return redirect("dashboard")


@login_required
def pair_donation(request, donation_id):
    donation = get_object_or_404(Donation, id=donation_id)

    if donation.user == request.user:
        messages.error(request, "You cannot pair with your own donation.")
        return redirect("dashboard")

    if donation.paired or donation.pending:
        messages.error(request, "This donation is already paired or pending.")
        return redirect("dashboard")

    # Find an available request for the current user
    req = Request.objects.filter(user=request.user, paired=False, pending=False).first()
    if not req:
        messages.error(request, "You do not have any available requests.")
        return redirect("dashboard")

    # Set pending state and link objects
    donation.initiator = request.user
    req.initiator = request.user

    donation.pending = True
    donation.request = req
    req.pending = True
    req.donation = donation

    donation.save()
    req.save()

    messages.success(request, "Pair request sent. Waiting for confirmation.")
    return redirect("dashboard")


@login_required
def accept_pair(request, object_type, object_id):
    # Get the object and its other side
    if object_type == "request":
        obj = get_object_or_404(Request, id=object_id)
        other_side = obj.donation
    elif object_type == "donation":
        obj = get_object_or_404(Donation, id=object_id)
        other_side = obj.request
    else:
        messages.error(request, "Invalid object type.")
        return redirect("dashboard")

    # Ensure both sides exist
    if not other_side:
        messages.error(request, "This pairing is not valid.")
        return redirect("dashboard")

    # Ensure this pairing is pending
    if not obj.pending:
        messages.error(request, "This pairing is not pending.")
        return redirect("dashboard")

    # Only the other user can confirm
    if obj.initiator == request.user:
        messages.error(request, "You cannot accept your own initiated pairing.")
        return redirect("dashboard")

    # Confirm the pairing
    obj.paired = True
    obj.pending = False
    other_side.paired = True
    other_side.pending = False

    obj.save()
    other_side.save()

    messages.success(request, "Pairing confirmed!")
    return redirect("dashboard")


@login_required
def donate_meal(request):
    if request.method == "POST":
        num_donations = Donation.objects.filter(user=request.user).count()
        if num_donations >= 2:
            messages.error(request, "You already have 2 donations. You cannot donate more.")
            return redirect("dashboard")

        image = request.FILES.get("image")

        Donation.objects.create(
            user=request.user,
            image=image,
        )
        messages.success(request, "Donation created!")
        return redirect("dashboard")


    return render(request, "users/donate_meal.html")



@admin_required
def admin_user_list(request):
    #admin sees users  and their status
    users = CustomUser.objects.all().order_by("username")
    return render(request, "users/admin_user_list.html", {"users": users})

#admin can suspend or reinstate user
@admin_required
def toggle_suspension(request, user_id):
    user = get_object_or_404(CustomUser, id=user_id)

    if user == request.user:
        messages.error(request, "You cannot suspend your own account from this page.")
        return redirect("admin-user-list")

    user.is_suspended = not user.is_suspended
    user.save(update_fields=["is_suspended"])

    status = "suspended" if user.is_suspended else "reinstated"
    messages.success(request, f"{user.display_name} has been {status}.")
    return redirect("admin-user-list")


@login_required
def flag_donation(request, donation_id):
    donation = get_object_or_404(Donation, id=donation_id)
    donation.is_flagged = True
    donation.flagged_by = request.user
    donation.flag_reason = request.POST.get("reason", "")
    donation.save()
    messages.success(request, "Donation flagged for admin review.")
    return redirect("dashboard")



@login_required
def flag_request(request, request_id):
    req = get_object_or_404(Request, id=request_id)
    req.is_flagged = True
    req.flagged_by = request.user
    req.flag_reason = request.POST.get("reason", "")
    req.save()
    messages.success(request, "Request flagged for admin review.")
    return redirect("dashboard")



@admin_required
def flagged_posts(request):
    donations = Donation.objects.filter(is_flagged=True, is_removed=False)
    requests = Request.objects.filter(is_flagged=True, is_removed=False)
    return render(request, "users/admin_flagged_posts.html", {
        "donations": donations,
        "requests": requests,
    })




@admin_required
def remove_donation(request, donation_id):
    donation = get_object_or_404(Donation, id=donation_id)
    donation.delete()
    messages.success(request, "Donation removed.")
    return redirect("flagged-posts")


@admin_required
def remove_request(request, request_id):
    req = get_object_or_404(Request, id=request_id)
    req.delete()
    messages.success(request, "Request removed.")
    return redirect("flagged-posts")



@admin_required
def allow_donation(request, donation_id):
    d = get_object_or_404(Donation, id=donation_id)
    d.is_flagged = False
    d.flag_reason = ""
    d.flagged_by = None
    d.save()
    return redirect("flagged-posts")


@admin_required
def allow_request(request, request_id):
    r = get_object_or_404(Request, id=request_id)
    r.is_flagged = False
    r.flag_reason = ""
    r.flagged_by = None
    r.save()
    return redirect("flagged-posts")