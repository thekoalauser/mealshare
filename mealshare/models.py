from django.db import models
from django.conf import settings
from django.utils import timezone
from django.core.validators import FileExtensionValidator

class UploadTest(models.Model):
    image = models.ImageField(upload_to="uploads/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Upload {self.id}"

def meal_image_upload_to(instance, filename):
    user_id = instance.user.id if instance.user_id else "anon"
    return f"meal_images/user_{user_id}/{filename}"

# Create your models here.
class Restaurant(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name
    
class Meal(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    restaurant = models.ForeignKey(Restaurant, related_name="meals", on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.name} from {self.restaurant.name}"
    
class Donation(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="donations", on_delete=models.CASCADE)
    date_added = models.DateTimeField(auto_now_add=True)
    request = models.ForeignKey('Request', related_name="donations", on_delete=models.CASCADE, null=True, blank=True)
    paired = models.BooleanField(default=False)
    pending = models.BooleanField(default=False)
    initiator = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="donation_initiated", on_delete=models.SET_NULL, null=True, blank=True)
    last_messager = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="last_sender_donation", on_delete=models.SET_NULL, null=True, blank=True)

    image = models.ImageField(
        upload_to=meal_image_upload_to,
        blank=True,
        null=True,
        validators=[FileExtensionValidator(allowed_extensions=["jpg", "jpeg", "png", "webp"])],
    )

    # flag donation posts
    is_flagged = models.BooleanField(default=False)
    is_removed = models.BooleanField(default=False)
    flag_reason = models.TextField(blank=True)
    flagged_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="flagged_donations",
        on_delete=models.SET_NULL, null=True, blank=True
    )

    def __str__(self):
        return f"Donation by {self.user.username}"


class Request(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="requests", on_delete=models.CASCADE)
    restaurant = models.ForeignKey(Restaurant, related_name="requests", on_delete=models.CASCADE)
    meal = models.ForeignKey(Meal, related_name="requests", on_delete=models.CASCADE)
    date_added = models.DateTimeField(auto_now_add=True)
    donation = models.ForeignKey(Donation, related_name="requests", on_delete=models.CASCADE, null=True, blank=True)
    paired = models.BooleanField(default=False)
    pending = models.BooleanField(default=False)
    initiator = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="request_initiated", on_delete=models.SET_NULL, null=True, blank=True)
    last_messager = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="last_sender_request", on_delete=models.SET_NULL, null=True, blank=True)

    image = models.ImageField(
        upload_to=meal_image_upload_to,
        blank=True,
        null=True,
        validators=[FileExtensionValidator(allowed_extensions=["jpg", "jpeg", "png", "webp"])],
    )

    #add flag for request posts
    is_flagged = models.BooleanField(default=False)
    is_removed = models.BooleanField(default=False)
    flag_reason = models.TextField(blank=True)
    flagged_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="flagged_requests",
        on_delete=models.SET_NULL, null=True, blank=True
    )

    def __str__(self):
        return f"Request by {self.user.username} for {self.meal.name} from {self.restaurant.name}"