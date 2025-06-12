from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User, auth

# Create your views here.
def index(request):
    return render(request, 'backend/login_register.html')

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        repassword = request.POST['repassword']

        if username == "" or email == "" or password == "" or repassword == "":
            messages.error(request, "All fields are required")
            return redirect('member')
        else :
            if password == repassword:
                if User.objects.filter(username=username).exists():
                    messages.error(request, "Username already exists")
                    return redirect('member')
                elif User.objects.filter(email=email).exists():
                    messages.error(request, "Email already exists")
                    return redirect('member')
                else:
                    user = User.objects.create_user(
                        username=username, 
                        email=email, 
                        password=password
                        )
                    user.save()
                    messages.success(request, "Registration successful")
                    return redirect('member')

def login(request):
    username = request.POST['username']
    password = request.POST['password']
    auth_user = auth.authenticate(username=username, password=password)
    if auth_user is not None:
        auth.login(request, auth_user)
        messages.success(request, "Login successful")
        return redirect('panel')
    else:
        messages.error(request, "Invalid credentials")
        return redirect('member')

def logout(request):
    auth.logout(request)
    messages.success(request, "Logout successful")
    return redirect('member')
