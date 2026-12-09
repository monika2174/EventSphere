
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.http import HttpResponseForbidden
from django.db import transaction
from django.db.models import Sum,Count, Q
from django.utils import timezone

from events.models import Event
from .models import Booking
from .forms import BookingForm


@login_required
def create_booking(request, slug):

    if request.user.role != 'attendee':
        messages.error(request, 'Only attendees can book tickets.')
        return redirect('accounts:dashboard')

    event = get_object_or_404(
        Event,
        slug=slug,
        status='upcoming',
        event_date__gte=timezone.localdate()
    )

    if request.method == 'POST':

        form = BookingForm(request.POST)

        if form.is_valid():

            quantity = form.cleaned_data['ticket_quantity']

            with transaction.atomic():

                locked_event = Event.objects.select_for_update().get(
                    pk=event.pk
                )

                booked_tickets = Booking.objects.filter(
                    event=locked_event,
                    booking_status__in=['pending', 'confirmed']
                ).aggregate(
                    total=Sum('ticket_quantity')
                )['total'] or 0

                available_tickets = (
                    locked_event.capacity - booked_tickets
                )

                if quantity > available_tickets:
                    messages.error(
                        request,
                        f'Only {available_tickets} tickets are available.'
                    )
                else:
                    booking = form.save(commit=False)
                    booking.attendee = request.user
                    booking.event = locked_event
                    booking.total_amount = (
                        locked_event.ticket_price * quantity
                    )
                    booking.save()

                    messages.success(
                        request,
                        'Your tickets have been booked successfully!'
                    )

                    return redirect(
                        'bookings:booking_success',
                        reference=booking.booking_reference
                    )

    else:
        form = BookingForm()

    return render(
        request,
        'bookings/create_booking.html',
        {
            'form': form,
            'event': event,
        }
    )


@login_required
def booking_success(request, reference):

    booking = get_object_or_404(
        Booking,
        booking_reference=reference,
        attendee=request.user
    )

    return render(
        request,
        'bookings/booking_success.html',
        {'booking': booking}
    )


@login_required
def my_bookings(request):

    if request.user.role != 'attendee':
        messages.error(
            request,
            'Only attendees can view their bookings.'
        )
        return redirect('accounts:dashboard')

    bookings = Booking.objects.filter(
        attendee=request.user
    ).select_related(
        'event',
        'event__category'
    ).order_by('-booked_at')

    return render(
        request,
        'bookings/my_bookings.html',
        {'bookings': bookings}
    )


@login_required
@require_POST
def cancel_booking(request, reference):

    if request.user.role != 'attendee':
        messages.error(request, 'Only attendees can cancel bookings.')
        return redirect('accounts:dashboard')

    booking = get_object_or_404(
        Booking,
        booking_reference=reference,
        attendee=request.user
    )

    if booking.booking_status == 'cancelled':
        messages.warning(request, 'This booking is already cancelled.')
    else:
        booking.booking_status = 'cancelled'
        booking.save()

        messages.success(request, 'Your booking has been cancelled.')

    return redirect('bookings:my_bookings')

@login_required
def organizer_bookings(request):

    if request.user.role != 'organizer':
        messages.error(
            request,
            'Only organizers can manage event bookings.'
        )
        return redirect('accounts:dashboard')

    bookings = Booking.objects.filter(
        event__organizer=request.user
    ).select_related(
        'attendee',
        'event',
        'event__category'
    ).order_by('-booked_at')

    return render(
        request,
        'bookings/organizer_bookings.html',
        {'bookings': bookings}
    )


@login_required
@require_POST
def update_booking_status(request, reference, action):

    if request.user.role != 'organizer':
        return HttpResponseForbidden(
            'Only organizers can update booking status.'
        )

    if action not in ['confirmed', 'rejected']:
        messages.error(request, 'Invalid booking action.')
        return redirect('bookings:organizer_bookings')

    booking = get_object_or_404(
        Booking,
        booking_reference=reference,
        event__organizer=request.user
    )

    if booking.booking_status != 'pending':
        messages.warning(
            request,
            'Only pending bookings can be updated.'
        )
    else:
        booking.booking_status = action
        booking.save()

        messages.success(
            request,
            f'Booking {action} successfully!'
        )

    return redirect('bookings:organizer_bookings')

@login_required
def organizer_analytics(request):

    if request.user.role != 'organizer':
        messages.error(
            request,
            'Only organizers can access analytics.'
        )
        return redirect('accounts:dashboard')

    # Get all events created by this organizer
    events = Event.objects.filter(
        organizer=request.user
    ).annotate(
        total_bookings=Count('bookings'),
        confirmed_bookings=Count(
            'bookings',
            filter=Q(bookings__booking_status='confirmed')
        ),
        pending_bookings=Count(
            'bookings',
            filter=Q(bookings__booking_status='pending')
        ),
        cancelled_bookings=Count(
            'bookings',
            filter=Q(bookings__booking_status='cancelled')
        ),
        rejected_bookings=Count(
            'bookings',
            filter=Q(bookings__booking_status='rejected')
        ),
        tickets_booked=Sum(
            'bookings__ticket_quantity',
            filter=Q(
                bookings__booking_status__in=['pending', 'confirmed']
            )
        ),
        booking_value=Sum(
            'bookings__total_amount',
            filter=Q(
                bookings__booking_status__in=['pending', 'confirmed']
            )
        )
    ).order_by('-created_at')

    # Overall statistics
    stats = Booking.objects.filter(
        event__organizer=request.user
    ).aggregate(
        total_bookings=Count('id'),

        confirmed_bookings=Count(
            'id',
            filter=Q(booking_status='confirmed')
        ),

        pending_bookings=Count(
            'id',
            filter=Q(booking_status='pending')
        ),

        cancelled_bookings=Count(
            'id',
            filter=Q(booking_status='cancelled')
        ),

        rejected_bookings=Count(
            'id',
            filter=Q(booking_status='rejected')
        ),

        tickets_booked=Sum(
            'ticket_quantity',
            filter=Q(
                booking_status__in=['pending', 'confirmed']
            )
        ),

        booking_value=Sum(
            'total_amount',
            filter=Q(
                booking_status__in=['pending', 'confirmed']
            )
        )
    )

    context = {
        'events': events,
        'total_events': events.count(),
        'stats': stats,
    }

    return render(
        request,
        'bookings/organizer_analytics.html',
        context
    )


