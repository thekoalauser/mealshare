from django.shortcuts import render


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