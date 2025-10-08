from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib import messages

# Create your views here.

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        password2 = request.POST['password2']

        if password != password2:
            messages.error(request, "passwords not matching")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exist")
            return redirect('register')   

        user = User.objects.create_user(username=username, password=password, email=email)
        user.save()
        messages.success(request, "Account created")
        return redirect('home')    

    return render(request, 'register.html')   

def home(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('book_list')
        else:
            messages.error(request, 'Invalid user')    
            return redirect('home')

    return render(request, 'home.html')

 