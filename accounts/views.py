
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate
from django.contrib.auth import login as auth_login
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.decorators import login_required

from .forms import RegisterForm
from events.forms import EventForm


def register(request):

    if request.user.is_authenticated:
        return redirect('events:home')

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Your account has been created successfully. Please log in.'
            )

            return redirect('accounts:login')

    else:
        form = RegisterForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


def user_login(request):

    # Allow access to the login page even if already logged in.
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            auth_login(request, user)

            messages.success(
                request,
                f'Welcome back, {user.username}!'
            )

            return redirect('accounts:dashboard')

        messages.error(
            request,
            'Invalid username or password.'
        )

    return render(request, 'accounts/login.html')


def user_logout(request):

    if request.method == 'POST':
        auth_logout(request)

        messages.success(
            request,
            'You have logged out successfully.'
        )

    return redirect('events:home')


@login_required
def dashboard(request):

    if request.user.role == 'organizer':
        return render(
            request,
            'accounts/organizer_dashboard.html'
        )

    return render(
        request,
        'accounts/attendee_dashboard.html'
    )


@login_required
def create_event(request):

    if request.user.role != 'organizer':
        messages.error(
            request,
            'Only organizers can create events.'
        )

        return redirect('accounts:dashboard')

    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES)

        if form.is_valid():
            event = form.save(commit=False)
            event.organizer = request.user
            event.save()

            messages.success(
                request,
                'Your event has been created successfully!'
            )

            return redirect(
                'events:event_detail',
                slug=event.slug
            )

    else:
        form = EventForm()

    return render(
        request,
        'events/create_event.html',
        {'form': form}
    )
