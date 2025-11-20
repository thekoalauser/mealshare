from django.db import models
from users.models import CustomUser as User 
from mealshare.models import Donation, Request

class Chat(models.Model):
    participants = models.ManyToManyField(User, related_name='chats')
    updated = models.DateTimeField(auto_now=True)
    donation = models.ForeignKey(Donation, related_name='chat', on_delete=models.SET_NULL, null=True, blank=True)
    request = models.ForeignKey(Request, related_name='chat', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return ", ".join([p.username for p in self.participants.all()])


class Message(models.Model):
    chat = models.ForeignKey(Chat, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
    text = models.TextField()
    time = models.DateTimeField(auto_now_add=True)

    is_flagged = models.BooleanField(default=False)
    flag_reason = models.TextField(blank=True)
    flagged_by = models.ForeignKey(
        User,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="flags_made",
    )
    is_removed = models.BooleanField(default=False)


    def __str__(self):
        return f"{self.sender}: {self.text[:30]}"
