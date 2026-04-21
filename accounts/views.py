from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from .forms import CustomUserCreationForm
from .models import StudentProfile

def home_view(request):
    return render(request, 'home.html')

def register_view(request):
    if request.user.is_authenticated:
        return redirect('accounts:home')
        
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # If student, create profile
            if user.role == 'student':
                StudentProfile.objects.create(user=user)
            
            login(request, user)
            
            # Redirect to role-specific dashboard or home
            if user.role == 'student':
                return redirect('applications:dashboard')
            else:
                return redirect('applications:recruiter_dashboard')
    else:
        form = CustomUserCreationForm()
        
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('accounts:home')
        
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if user.role == 'student':
                return redirect('applications:dashboard')
            elif user.role == 'recruiter':
                return redirect('applications:recruiter_dashboard')
            else:
                return redirect('accounts:home')
    else:
        form = AuthenticationForm()
        
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('accounts:home')
