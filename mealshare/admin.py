from django.contrib import admin
<<<<<<< HEAD
from django.contrib import admin
from .models import UploadTest
admin.site.register(UploadTest)

=======
from .models import Restaurant, Meal, Donation, Request

admin.site.register(Restaurant)
admin.site.register(Meal)
admin.site.register(Donation)
admin.site.register(Request)
>>>>>>> 4a2d021099d8baeeafc331c3bbf8fd7129a2d0f8

# Register your models here.
