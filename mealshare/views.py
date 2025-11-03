from django.shortcuts import render, redirect
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
from django.contrib.auth.decorators import login_required
from django.utils import timezone

meals = [
    {
        'name': 'User1 ',
        'amount':  1,
        'avaliable': 'Monday',
        'date_posted': 'April 20, 2024'
    },
    {
        'name': 'User2',
        'amount':  2,
        'avaliable': 'Tuesday - Thursday' ,
        'date_posted': 'April 21, 2024'
    },
    {
        'name': 'User3',
        'amount':  3,
        'avaliable': 'Friday',
        'date_posted': 'April 22, 2024'
    }
]
# Create your views here.
def home(request):
    context = {
        'meals': meals
    }
    return render(request, 'mealshare/home.html', context)

def about(request):
    return render(request, 'mealshare/about.html', {'title': 'About'})

# def upload_file(request):
#     if request.method == "POST" and request.FILES.get("file"):
#         f = request.FILES["file"]
#         path = default_storage.save(f.name, ContentFile(f.read()))
#         url = default_storage.url(path)
#         return render(request, "mealshare/upload.html", {"uploaded": True, "url": url})
#     return render(request, "mealshare/upload.html")


@login_required
def upload_file(request):
    url = None
    uploaded = False
    if request.method == "POST" and request.FILES.get("file"):
        f = request.FILES["file"]

        # Option A: save via storage directly (simple & reliable)
        key = f"uploads/{timezone.now().strftime('%Y%m%d_%H%M%S')}_{f.name}"
        saved_key = default_storage.save(key, f)   # goes to S3 because DEFAULT_FILE_STORAGE is S3
        url = default_storage.url(saved_key)

        # Option B (alternative): use your model with ImageField
        # obj = UploadTest.objects.create(image=f)
        # url = obj.image.url

        uploaded = True

    return render(request, "mealshare/upload.html", {"uploaded": uploaded, "url": url})