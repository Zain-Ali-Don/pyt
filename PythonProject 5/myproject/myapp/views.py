from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.hashers import make_password


# Home Page
def home(request):
    return render(request, "myapp/Index.html")


# Register
def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return redirect("register")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken!")
            return redirect("register")

        # Save new user
        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        messages.success(request, "Registration successful! Please login.")
        return redirect("login")

    return render(request, "myapp/register.html")


# Login
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome {username}, login successful!")
            return redirect("home")
        else:
            messages.error(request, "Invalid username or password")
            return redirect("login")

    return render(request, "myapp/login.html")


# Logout
def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("login")


# Forgot Password
def forgot_password(request):
    if request.method == "POST":
        username = request.POST.get("username")
        new_password = request.POST.get("new_password")
        confirm_password = request.POST.get("confirm_password")

        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            messages.error(request, "User not found!")
            return redirect("forgot_password")

        if new_password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return redirect("forgot_password")

        # Update password
        user.password = make_password(new_password)
        user.save()
        messages.success(request, "Password reset successful! Please login.")
        return redirect("login")

    return render(request, "myapp/forgot_password.html")


# Other pages
def about(request):
    return render(request, "myapp/about.html")

def contact(request):
    return render(request, "myapp/contact.html")

def feedback(request):
    return render(request, "myapp/feedback.html")

def faq(request):
    return render(request, "myapp/faq.html")

def teams(request):
    return render(request, "myapp/teams.html")

def testimonials(request):
    return render(request, "myapp/testimonials.html")

def error(request):
    return render(request, "myapp/error.html")
