
from django.http import HttpResponseRedirect
from django.shortcuts import render
from .models import Artiles, Tour, Decor
from users.models import User
# Create your views here.


def index(request):
    return render(request, 'vouchers/index.html')

def contact(request):
    return render(request, 'vouchers/contact.html')
   
def news(request):
    news = Artiles.objects.all()
    return render(request, 'vouchers/news.html', {'news': news})

def tours(request):
    tours = Tour.objects.all()
    return render(request, 'vouchers/tours.html',{'tours': tours})


def decor_add(requset,tour_id):
    tour = Tour.objects.get(id = tour_id)
    decors = Decor.objects.filter(user = requset.user, tour = tour)

    if not decors.exitsts():
        Decor.objects.create(user = requset.user,tour = tour, quantity=1)
    else:
        decor = decors.firsts()
        decor.quantity +=1
        decor.save()
    return HttpResponseRedirect(requset.META['HTTP_REFERER'])