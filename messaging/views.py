from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from .models import Message
from .models import Chat
import json 
from django.contrib.auth.decorators import login_required
from users.models import CustomUser as User

def chat_api(request, chat_id):
    if request.method == 'GET':
        messages = Message.objects.filter(chat_id=chat_id).order_by('time').values('sender__username', 'text')
        return JsonResponse(list(messages), safe=False)

    elif request.method == 'POST':
        data = json.loads(request.body)
        chat_id = data.get('chat_id')
        chat = get_object_or_404(Chat, id=chat_id)
        Message.objects.create(chat=chat, sender=request.user, text=data.get('content'))
        return JsonResponse({'status': 'success'})

def enter_chat(request, chat_id):
    return render(request, 'messaging/chat.html', {'chat_id': chat_id})

@login_required
def select_users_for_chat(request):
    all_users = User.objects.exclude(id=request.user.id)  # don’t include yourself

    if request.method == 'POST':
        selected_user_ids = request.POST.getlist('users')  # list of user IDs
        selected_users = list(User.objects.filter(id__in=selected_user_ids))

        # Include the current user in the chat
        all_participants = selected_users + [request.user]

        # Try to find an existing chat with exactly these users
        existing_chat = None
        for chat in Chat.objects.all():
            if set(chat.participants.all()) == set(all_participants):
                existing_chat = chat
                break

        # If none found, create a new one
        if not existing_chat:
            existing_chat = Chat.objects.create()
            existing_chat.participants.set(all_participants)

        return redirect('enter_chat', chat_id=existing_chat.id)

    return render(request, 'messaging/select_users.html', {'users': all_users})