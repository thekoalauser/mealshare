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

urlpatterns = [
<<<<<<< HEAD
    path('admin/', admin.site.urls),
    path('logout', user_views.logout_view),
    path('', include('mealshare.urls')),
    path('accounts/', include('allauth.urls')),
    path('profile/', user_views.profile, name='profile'),
    path('dashboard/', user_views.user_dashboard, name='dashboard'),
    path('donate_meal/', user_views.donate_meal, name='donate-meal'),
    path('request_meal/', user_views.request_meal, name='request-meal'),
    path('messaging/', include('messaging.urls')),
=======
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

    # User-facing views
    path("logout/", user_views.logout_view, name="logout"),
    path("profile/", user_views.profile, name="profile"),
    path("dashboard/", user_views.user_dashboard, name="dashboard"),
    path("donate_meal/", user_views.donate_meal, name="donate-meal"),
    path("request_meal/", user_views.request_meal, name="request-meal"),
>>>>>>> 982e107cc5b725cb4ce3b5c29859e5e22b8b15ff
]
