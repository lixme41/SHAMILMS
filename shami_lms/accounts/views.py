from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.contrib.admin.sites import AdminSite
from django.http import HttpResponse
from .models import User


def admin_required(view_func):
    """Decorator to restrict access to admin users only"""
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_admin_user:
            return redirect('toxic_login')
        return view_func(request, *args, **kwargs)
    return wrapper


def toxic_login(request):
    """Hidden admin login page at /toxic/"""
    if request.user.is_authenticated and request.user.is_admin_user:
        return redirect('toxic_admin')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            if user.is_admin_user:
                login(request, user)
                messages.success(request, 'Welcome to the control panel.')
                return redirect('toxic_admin')
            else:
                messages.error(request, 'Access denied.')
        else:
            messages.error(request, 'Invalid credentials.')
    
    return render(request, 'accounts/toxic_login.html')


@admin_required
def toxic_admin(request):
    """Custom admin panel - shows Django admin in an iframe"""
    return render(request, 'accounts/toxic_admin.html')


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            if user.is_admin_user:
                messages.error(request, 'Invalid username or password')
                return render(request, 'accounts/login.html')
            
            login(request, user)
            messages.success(request, f'Welcome back, {username}!')
            return redirect('dashboard')
        messages.error(request, 'Invalid username or password')
    
    return render(request, 'accounts/login.html')


def signup_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        role = request.POST.get('role', 'student')
        level = request.POST.get('level', '')
        school = request.POST.get('school', '')
        phone = request.POST.get('phone', '')
        full_name = request.POST.get('full_name', '')
        
        if password1 != password2:
            messages.error(request, 'Passwords do not match!')
            return render(request, 'accounts/signup.html')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken!')
            return render(request, 'accounts/signup.html')
        
        user = User.objects.create_user(
            username=username, email=email, password=password1,
            role=role, level=level, school=school, phone=phone
        )
        
        if full_name:
            parts = full_name.split(' ', 1)
            user.first_name = parts[0]
            if len(parts) > 1:
                user.last_name = parts[1]
        
        user.save()
        login(request, user)
        messages.success(request, 'Account created successfully! Welcome to SHAMI!')
        return redirect('dashboard')
    
    return render(request, 'accounts/signup.html')


def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('home')


@login_required
def profile_view(request):
    return render(request, 'accounts/profile.html')


@login_required
def dashboard(request):
    return render(request, 'accounts/dashboard.html')