"""
URL configuration for mealexchange_cs3240 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from users import views as user_views
from mealshare import views as mealshare_views

urlpatterns = [
    # path('admin/', admin.site.urls),
    # path("", include("mealshare.urls")),
    # path('logout', user_views.logout_view),
    # path('', include('mealshare.urls')),
    # path('accounts/', include('allauth.urls')),
    # path('profile/', user_views.profile, name='profile'),
    # path('dashboard/', user_views.user_dashboard, name='dashboard'),
    # path('donate_meal/', user_views.donate_meal, name='donate-meal'),
    # path('request_meal/', user_views.request_meal, name='request-meal'),
    # path("upload/", views.upload_file, name="upload_file"),
    path("admin/", admin.site.urls),

    # App URLConfs
    path("", include("mealshare.urls")),          # main app routes (includes /upload/ etc.)
    path("accounts/", include("allauth.urls")),   # django-allauth

    path('', mealshare_views.home, name='mealshare-home'),  # if you have a home view
    path('upload/', mealshare_views.upload_file, name='upload_file'),
    #path('users/', include('users.urls')),  # if you have a users app urls.py


    # User-facing views
    path("logout/", user_views.logout_view, name="logout"),
    path("profile/", user_views.profile, name="profile"),
    path("profile/photo/", user_views.upload_profile_photo, name="profile-photo"),
    path("profile/delete/", user_views.delete_profile, name="delete-profile"),
    path("dashboard/", user_views.user_dashboard, name="dashboard"),
    path("donate/", user_views.donate_meal, name="donate-meal"),
    path("select_restaurant/", user_views.select_restaurant, name="select-restaurant"),
    path("select_meal/<int:restaurant_id>/", user_views.select_meal, name="select-meal"),
    path('messaging/', include('messaging.urls')),
    path("pair-request/<int:request_id>/", user_views.pair_request, name="pair_request"),
    path("pair-donation/<int:donation_id>/", user_views.pair_donation, name="pair_donation"),
    path("accept-pair/<str:object_type>/<int:object_id>/", user_views.accept_pair, name="accept_pair"),
    path("flag/donation/<int:donation_id>/", user_views.flag_donation, name="flag-donation"),
    path("flag/request/<int:request_id>/", user_views.flag_request, name="flag-request"),

    #admin urls
    path("app-admin/users/", user_views.admin_user_list, name="admin-user-list"),
    path("app-admin/users/<int:user_id>/toggle/", user_views.toggle_suspension, name="admin-toggle-suspension"),

    path("app-admin/flagged-posts/", user_views.flagged_posts, name="flagged-posts"),
    path("app-admin/flagged-posts/remove-donation/<int:donation_id>/", user_views.remove_donation, name="remove-donation"),
    path("app-admin/flagged-posts/remove-request/<int:request_id>/", user_views.remove_request, name="remove-request"),
    path("app-admin/flagged-posts/allow-donation/<int:donation_id>/", user_views.allow_donation, name="allow-donation"),
    path("app-admin/flagged-posts/allow-request/<int:request_id>/", user_views.allow_request, name="allow-request"),


]
