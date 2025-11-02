from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='mealshare-home'),
    path('about/', views.about, name='mealshare-about'),
    path("upload/", views.upload_file, name="upload_file"),
]