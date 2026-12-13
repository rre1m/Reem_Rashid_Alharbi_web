from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from django.utils.http import url_has_allowed_host_and_scheme


# Task 1: register page  ->  /users/register
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'You have successfully registered. Please log in.')
            return redirect('users.login')
        messages.error(request, 'Registration failed. Please fix the errors below.')
    else:
        form = UserCreationForm()
    return render(request, 'usermodule/register.html', {'form': form})


# Task 2: login page  ->  /users/login
def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Login successfully. Welcome, ' + user.username + '!')
            next_url = request.GET.get('next')
            if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
                return redirect(next_url)
            return redirect('books.lab11_t1_list')
        messages.error(request, 'Invalid username or password.')
    return render(request, 'usermodule/login.html')


# Task 4: logout link  ->  /users/logout
def user_logout(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('users.login')