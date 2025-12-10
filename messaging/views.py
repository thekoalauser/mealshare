from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Message
from .models import Chat
import json 
from django.contrib.auth.decorators import login_required
from users.models import CustomUser as User
from mealshare.models import Donation, Request
from django.utils import timezone
from users.views import user_dashboard

#admin required function
def admin_required(view_func):
    return user_passes_test(
        lambda u: u.is_authenticated and u.is_staff
    )(view_func)


def chat_api(request, chat_id):
    if request.method == 'GET':
        chat = get_object_or_404(Chat, id=chat_id)
        
        # fetch full objects, not values()
        messages = Message.objects.filter(chat_id=chat_id, is_removed=False) \
                                  .select_related('sender') \
                                  .order_by('time')

        data = []
        for msg in messages:
            data.append({
                "id": msg.id,
                "text": msg.text,
                "sender_username": msg.sender.username,
                "sender_display_name": msg.sender.display_name,  # << ADDED
                "time": msg.time.strftime("%Y-%m-%d %H:%M"),
            })

        return JsonResponse(data, safe=False)

    elif request.method == 'POST':
        data = json.loads(request.body)
        chat_id = data.get('chat_id')
        chat = get_object_or_404(Chat, id=chat_id)

        Message.objects.create(
            chat=chat,
            sender=request.user,
            text=data.get('content')
        )

        chat.updated = timezone.now()

        chat.donation.last_messager = request.user
        chat.donation.save(update_fields=['last_messager'])

        chat.request.last_messager = request.user
        chat.request.save(update_fields=['last_messager'])

        chat.save(update_fields=['updated'])

        return JsonResponse({'status': 'success'})

def enter_chat(request, chat_id):
    chat = get_object_or_404(Chat, id=chat_id)
    participants = chat.participants.exclude(id=request.user.id)
    return render(request, 'messaging/chat.html', {'chat_id': chat_id, 'participants': participants})

def complete_donation(request, chat_id):
    try:
        chat = get_object_or_404(Chat, id = chat_id)
        print(chat.donation)
        print(chat.request)
        chat.donation.delete()
        chat.request.delete()
        chat.delete()
        return user_dashboard(request)
    except:
        return user_dashboard(request)

def create_chat(request, d_id, r_id):
    d = get_object_or_404(Donation, id=d_id)
    print(d_id)
    print(r_id)
    r = get_object_or_404(Request, id=r_id)
    users = [d.user, r.user]

    existing_chat = None
    for chat in Chat.objects.all():
        if set(chat.participants.all()) == set(users):
            existing_chat = chat
            existing_chat.donation = d
            existing_chat.request = r
            existing_chat.save()
            break

    # If none found, create a new one
    if not existing_chat:
        existing_chat = Chat.objects.create()
        existing_chat.participants.set(users)
        existing_chat.donation = d
        existing_chat.request = r
        existing_chat.save()


    return redirect('enter_chat', chat_id=existing_chat.id)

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


#flag message (any user), alter message (admin)
@login_required
def flag_message(request, message_id):
    message = get_object_or_404(Message, id=message_id)

    if request.method == "POST":
        reason = request.POST.get("reason", "").strip()
        message.is_flagged = True
        message.flag_reason = reason
        message.flagged_by = request.user
        message.save()

        messages.success(request, "Message has been flagged for review.")
        return redirect("enter_chat", chat_id=message.chat_id)

    return render(request, "messaging/flag_message.html", {"message": message})


@admin_required
def flagged_messages(request):
    flagged = Message.objects.filter(
        is_flagged=True,
        is_removed=False
    ).order_by("-time")
    return render(request, "messaging/flagged_messages.html", {"messages": flagged})

@admin_required
def remove_message(request, message_id):
    msg = get_object_or_404(Message, id=message_id)
    msg.is_removed = True

    msg.is_flagged = False
    msg.flag_reason = ""
    msg.flagged_by = None

    msg.save(update_fields=["is_removed", "is_flagged", "flag_reason", "flagged_by"])

    messages.success(request, "Message removed.")
    return redirect("flagged-messages")


@admin_required
def edit_message(request, message_id):
    msg = get_object_or_404(Message, id=message_id)

    if request.method == "POST":
        new_text = request.POST.get("text", "").strip()
        if new_text:
            msg.text = new_text

            msg.is_flagged = False
            msg.flag_reason = ""
            msg.flagged_by = None

            msg.save(update_fields=["text", "is_flagged", "flag_reason", "flagged_by"])

            messages.success(request, "Message updated.")

        return redirect("flagged-messages")

    return render(request, "messaging/edit_message.html", {"message": msg})