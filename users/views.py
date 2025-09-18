from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout

def welcome_page(request):
    return render(request, 'welcome.html')

def signup_view(request):
    # Placeholder for signup functionality
    return render(request, 'signup.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            # Redirect based on role
            if user.is_client():
                return redirect('client_dashboard')
            elif user.is_counselor():
                return redirect('counselor_dashboard')
            elif user.is_admin():
                return redirect('admin_dashboard')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('login')
