from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth import get_user_model
from django.http import HttpResponse

User = get_user_model()

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        phone = request.POST.get('phone')

        user = User.objects.create_user(
            username=username,
            password=password,
            phone=phone
        )
        return HttpResponse("User Registered Successfully")

    return HttpResponse("Register Page")


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return HttpResponse("Login Successful")
        else:
            return HttpResponse("Invalid Credentials")

    return HttpResponse("Login Page")


def user_logout(request):
    logout(request)
    return HttpResponse("Logged Out")


def profile(request):
    if request.user.is_authenticated:
        return HttpResponse(f"Welcome {request.user.username}")
    return HttpResponse("You must login first")
