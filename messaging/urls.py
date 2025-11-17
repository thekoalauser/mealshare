from django.urls import path
from . import views

urlpatterns = [
    
    path('select_users/', views.select_users_for_chat, name='select_users_for_chat'),
    path('<int:chat_id>/', views.enter_chat, name='enter_chat'),
    path('<int:chat_id>/chat/', views.chat_api, name='chat_api'),
    path('<int:d_id>/<int:r_id>/', views.create_chat, name="create_chat"),
    path('<int:chat_id>/complete_donation/', views.complete_donation, name='complete_donation'),
]