from django.shortcuts import render,HttpResponseRedirect
from django.contrib import auth,messages
from django.urls import reverse

from users.forms import UserAuthorizationForm, UserClientForm,UserRegistrationForm
from users.models import User
from tour.models import Decor
from vouchers.models import Decor
# Create your views here.

def authorization(request):
    if request.method == 'POST':
        form = UserAuthorizationForm(data=request.POST)
        if form.is_valid():
            username = request.POST['username']
            password = request.POST['password']
            user = auth.authenticate(username = username, password = password)
            if user:
                auth.login(request,user)
                return HttpResponseRedirect(reverse('index'))
    else:
        form = UserAuthorizationForm()
    context = {'form': form}
    return render(request, 'users/authorization.html',context)

def registration(request):
    if request.method == 'POST':
        form = UserRegistrationForm(data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Вы успешно зарегистрированы!')
            return HttpResponseRedirect(reverse('users:authorization'))
    else:   
        form = UserRegistrationForm()
    context = {'form': form}     
    return render(request,'users/registration.html',context)

def client(request):
    if request.method == 'POST':
        form = UserClientForm(data=request.POST)
        if form.is_valid():
            form.save()
            return  HttpResponseRedirect(reverse('users:client'))
        else:
            print(form.errors)
    else:
        form = UserClientForm()
    context = {
        'title':'TRAVE - Клиент',
        'form':form,
        'decor':Decor.objects.all(),
}
    return render(request,'users/client.html',context)

def logout(request):
    auth.logout(request)
    return HttpResponseRedirect(reverse('index'))
    