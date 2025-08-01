from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.utils import timezone
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm, FirstFactorAuthenticationForm, SecondFactorForm
from .models import CustomUser

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.rgb_pattern = form.cleaned_data['rgb_pattern']
            user.image_sequence = form.cleaned_data['image_sequence']
            user.save()
            login(request, user)
            request.session['second_factor_verified'] = True
            return redirect('dashboard')
        else:
            messages.error(request, 'Please correct the errors in the form.')
    else:
        form = CustomUserCreationForm()
    return render(request, 'register.html', {'form': form})

def login_first(request):
    if request.method == 'POST':
        form = FirstFactorAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            request.session['second_factor_verified'] = False
            return redirect('login_second')
        else:
            messages.error(request, 'Invalid credentials.')
    else:
        form = FirstFactorAuthenticationForm(request)
    return render(request, 'login_first.html', {'form': form})

@login_required
def login_second(request):
    user = request.user
    if request.method == 'POST':
        form = SecondFactorForm(request.POST)
        if form.is_valid():
            rgb = form.cleaned_data['rgb_pattern']
            seq = form.cleaned_data['image_sequence']
            if rgb == user.rgb_pattern and seq == user.image_sequence:
                request.session['second_factor_verified'] = True
                messages.success(request, 'Authentication complete.')
                return redirect('dashboard')
            else:
                user.failed_login_attempts += 1
                user.last_failed_at = timezone.now()
                user.save()
                messages.error(request, 'Second factor verification failed.')
        else:
            messages.error(request, 'Invalid submission.')
    else:
        form = SecondFactorForm()
    return render(request, 'login_second.html', {'form': form, 'username': user.username})

@login_required
def dashboard(request):
    if not request.session.get('second_factor_verified'):
        return redirect('login_second')
    return render(request, 'dashboard.html')

def logout_view(request):
    logout(request)
    return redirect('login_first')
