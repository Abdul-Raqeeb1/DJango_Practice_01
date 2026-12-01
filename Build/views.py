from django.shortcuts import render , redirect
from django.contrib.auth.models import User
from django.contrib.auth import login as auth_login , logout , authenticate
from django.contrib import messages

# Create your views here.

# Main Page (Home page)
def home(request):

    user = request.user.username

    return render(request,'home_page.html')


# Account Create (New User Add)

def account_create(request):

    if request.method  == 'POST':
        user = User.objects.create(
            username = request.POST.get('username'),
            email = request.POST.get('email'),
        )

        user.set_password(request.POST.get('password'))
        user.save()
        return redirect('login_page')

    return render(request,'account_create.html')

# Login User

def login_user(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username = username,
            password = password
        )

        if user:
            auth_login(request, user)
            messages.success(request, "Logged in successfully!")
            return redirect('home_page')
        else:
            messages.error(request,'Invaild Username and Password')
            return redirect('login_page')

    return render(request, 'login_page.html')

# User Logout

def logout_user(request):

    logout(request)
    messages.success(request, 'Successfully Logout')
    return redirect('login_page')