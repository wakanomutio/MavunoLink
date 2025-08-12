from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('marketplace:home')  # Redirect to marketplace or dashboard
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'accounts/login.html')


from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import login

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()
        confirm_password = request.POST.get('confirm_password', '').strip()
        role = request.POST.get('role', '').strip()
        location = request.POST.get('location', '').strip()
        phone = request.POST.get('phone', '').strip()

        # Check passwords match
        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect('accounts:register')

        # Check username exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
            return redirect('accounts:register')

        # Create user
        user = User.objects.create_user(username=username, password=password)
        user.save()

        # Optionally save extra info somewhere
        # Example: profile model (if you have one)

        login(request, user)  # Auto-login
        messages.success(request, "Registration successful.")
        return redirect('marketplace:home')

    return render(request, 'accounts/register.html')

def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('login')
