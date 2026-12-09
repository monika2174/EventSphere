
from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Avg

from .models import Event, Category, Review
from .forms import EventForm, ReviewForm
from bookings.models import Booking


def home(request):
    search_query = request.GET.get('q', '').strip()
    category_id = request.GET.get('category', '').strip()

    events = Event.objects.filter(
        status='upcoming',
        event_date__gte=timezone.localdate()
    ).select_related(
        'category', 'organizer'
    ).order_by('event_date')

    if search_query:
        events = events.filter(
            title__icontains=search_query
        ) | events.filter(
            venue__icontains=search_query
        )

    if category_id:
        events = events.filter(category__id=category_id)

    categories = Category.objects.all().order_by('name')

    context = {
        'events': events,
        'categories': categories,
        'search_query': search_query,
        'selected_category': category_id,
    }

    return render(request, 'events/home.html', context)


def event_detail(request, slug):
    event = get_object_or_404(
        Event.objects.select_related('category', 'organizer'),
        slug=slug
    )

    existing_review = None
    can_review = False

    if request.user.is_authenticated and request.user.role == 'attendee':
        existing_review = Review.objects.filter(
            event=event,
            attendee=request.user
        ).first()

        has_confirmed_booking = Booking.objects.filter(
            event=event,
            attendee=request.user,
            booking_status='confirmed'
        ).exists()

        can_review = (
            event.status == 'completed'
            and has_confirmed_booking
        )

    if request.method == 'POST':
        if not request.user.is_authenticated:
            messages.error(request, 'Please log in to submit a review.')
            return redirect('accounts:login')

        if request.user.role != 'attendee':
            messages.error(request, 'Only attendees can submit reviews.')
            return redirect('events:event_detail', slug=event.slug)

        if not can_review:
            messages.error(
                request,
                'You can review this event only after it is completed '
                'and you have a confirmed booking.'
            )
            return redirect('events:event_detail', slug=event.slug)

        review_form = ReviewForm(
            request.POST,
            instance=existing_review
        )

        if review_form.is_valid():
            review = review_form.save(commit=False)
            review.event = event
            review.attendee = request.user
            review.save()

            messages.success(
                request,
                'Your review has been submitted successfully!'
            )

            return redirect('events:event_detail', slug=event.slug)

    else:
        review_form = ReviewForm(instance=existing_review)

    reviews = event.reviews.select_related(
        'attendee'
    ).all()

    rating_data = reviews.aggregate(
        average_rating=Avg('rating')
    )

    context = {
        'event': event,
        'reviews': reviews,
        'average_rating': rating_data['average_rating'],
        'review_count': reviews.count(),
        'review_form': review_form,
        'can_review': can_review,
        'existing_review': existing_review,
    }

    return render(
        request,
        'events/event_detail.html',
        context
    )


@login_required
def create_event(request):
    if request.user.role != 'organizer':
        messages.error(request, 'Only organizers can create events.')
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

            return redirect('events:event_detail', slug=event.slug)
    else:
        form = EventForm()

    return render(
        request,
        'events/create_event.html',
        {'form': form}
    )


@login_required
def my_events(request):
    if request.user.role != 'organizer':
        messages.error(request, 'Only organizers can access this page.')
        return redirect('accounts:dashboard')

    events = Event.objects.filter(
        organizer=request.user
    ).select_related(
        'category'
    ).order_by('-created_at')

    return render(
        request,
        'events/my_events.html',
        {'events': events}
    )


@login_required
def edit_event(request, slug):
    event = get_object_or_404(
        Event,
        slug=slug,
        organizer=request.user
    )

    if request.user.role != 'organizer':
        messages.error(request, 'Only organizers can edit events.')
        return redirect('accounts:dashboard')

    if request.method == 'POST':
        form = EventForm(
            request.POST,
            request.FILES,
            instance=event
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Event updated successfully!'
            )

            return redirect('events:my_events')
    else:
        form = EventForm(instance=event)

    return render(
        request,
        'events/edit_event.html',
        {'form': form, 'event': event}
    )


@login_required
def delete_event(request, slug):
    event = get_object_or_404(
        Event,
        slug=slug,
        organizer=request.user
    )

    if request.user.role != 'organizer':
        messages.error(request, 'Only organizers can delete events.')
        return redirect('accounts:dashboard')

    if request.method == 'POST':
        event.delete()

        messages.success(
            request,
            'Event deleted successfully!'
        )

        return redirect('events:my_events')

    return render(
        request,
        'events/delete_event.html',
        {'event': event}
    )
