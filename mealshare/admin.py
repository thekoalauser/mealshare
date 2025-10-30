from django.contrib import admin
from .models import Restaurant, Meal, Donation, Request

admin.site.register(Restaurant)
admin.site.register(Meal)
admin.site.register(Donation)
admin.site.register(Request)

# Register your models here.
