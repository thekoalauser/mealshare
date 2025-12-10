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

    nickname = models.CharField(max_length=50, blank=True)
    bio = models.TextField(blank=True)
    sustainability_interests = models.TextField(blank=True)

    profile_image = models.ImageField(
        upload_to=user_profile_upload_to,
        blank=True,
        null=True,
        validators=[FileExtensionValidator(allowed_extensions=["jpg", "jpeg", "png", "webp"])],
    )

    allowed_image_viewers = models.ManyToManyField(
        "self",
        symmetrical=False,
        blank=True,
        related_name="allowed_to_view_images_of",
    )

    onboarding_complete = models.BooleanField(default=False)

    #MARK IF ACCOUNT IS SUSPENDED
    is_suspended = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        self.is_staff = self.user_type == 'admin'
        super().save(*args, **kwargs)

    @property
    def display_name(self):
        if self.nickname:
            return self.nickname
        full_name = self.get_full_name()
        if full_name:
            return full_name
        return self.username

    @property
    def user_type_label(self):
        return dict(self.USER_TYPE_CHOICES).get(self.user_type, self.user_type)

    def __str__(self):
        return f"{self.display_name} ({self.user_type_label})"
