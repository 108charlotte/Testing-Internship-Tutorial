from django.shortcuts import render
from django.http import JsonResponse
import json
from django.views.decorators.csrf import ensure_csrf_cookie
# Django's built-in user model, which includes authentication functionality
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

# Create your views here.

# ensures the user receives a CSRF token
@ensure_csrf_cookie
def verify_login(request): 
    if request.method == "POST": 
        data = json.loads(request.body)
        username = data.get("username")
        password = data.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None: 
            login(request, user)
            return JsonResponse({"error": "None, login successful"})
        return JsonResponse({"error": "Username and/or password incorrect"})
    return JsonResponse({"error": "Needs a post request to log user in"})

@ensure_csrf_cookie
def save_register(request): 
    if request.method == "POST": 
        data = json.loads(request.body)
        username = data.get("username")
        password = data.get("password")
        confirm_password = data.get("confirm_password")

        if not username or not password or not confirm_password:
            return JsonResponse({"error": "Username and password required"})

        if confirm_password != password:
            return JsonResponse({"error": "Passwords don't match"})

        username_exists = User.objects.filter(username=username).exists()
        if username_exists: 
            return JsonResponse({"error": "Username already taken"})

        new_user = User.objects.create_user(username=username, password=password)
        login(request, new_user)

        return JsonResponse({"error": "None, user creation successful"})
    return JsonResponse({"error": "Needs a post request to register new user"})

@ensure_csrf_cookie
def logout_user(request): 
    if request.method == "POST": 
        logout(request)
        return JsonResponse({"error": "None, logged out successfully"})
    return JsonResponse({"error": "Needs a post request to log out current user"})