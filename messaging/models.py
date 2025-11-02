from django.db import models
from users.models import CustomUser as User 


class Chat(models.Model):
    participants = models.ManyToManyField(User, related_name='chats')
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return ", ".join([p.username for p in self.participants.all()])

class Message(models.Model):
    chat = models.ForeignKey(Chat, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
    text = models.TextField()
    time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sender}: {self.text[:30]}"
