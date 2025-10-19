from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'mealshare/home.html')

def about(request):
    return render(request, 'mealshare/about.html', {'title': 'About'})