from django.contrib import admin
from .models import UploadTest, Restaurant, Meal, Donation, Request

admin.site.register(UploadTest)
admin.site.register(Restaurant)
admin.site.register(Meal)
admin.site.register(Donation)
admin.site.register(Request)
