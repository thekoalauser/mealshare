from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import FileExtensionValidator



def user_profile_upload_to(instance, filename):
    return f"profile_pics/user_{instance.id}/{filename}"

class CustomUser(AbstractUser):
    USER_TYPE_CHOICES = (
        ('regular', 'Regular User'),
        ('admin', 'Administrator'),
    )
    user_type = models.CharField(max_length=20, choices=USER_TYPE_CHOICES, default='regular')

    profile_image = models.ImageField(
        upload_to=user_profile_upload_to,
        blank=True,
        null=True,
        validators=[FileExtensionValidator(allowed_extensions=["jpg", "jpeg", "png", "webp"])],
    )

    def save(self, *args, **kwargs):
        self.is_staff = self.user_type == 'admin'
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.username} ({self.get_user_type_display()})"








# Create your models here.