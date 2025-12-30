from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from . models import *
from . forms import *
from django.contrib import messages
from django.contrib.auth.decorators import login_required


def register(request):
    form = RegisterForm()
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully')
            return redirect('login')
    context = {'form': form}
    return render(request, 'register.html', context)

@login_required
def logout(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully')
    return redirect('login')

@login_required
def profile_edit(request):
    user = request.user
    form = ProfileEditForm(instance=user)
    if request.method == 'POST':
        form = ProfileEditForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully')
            return redirect('profile_edit')
    context = {'form': form}
    return render(request, 'profile_edit.html', context)

@login_required
def profile_view(request):
    return render(request, 'profile.html')