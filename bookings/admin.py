
from django.contrib import admin
from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):

    list_display = (
        'booking_reference',
        'attendee',
        'event',
        'ticket_quantity',
        'total_amount',
        'booking_status',
        'payment_status',
        'booked_at',
    )

    list_filter = (
        'booking_status',
        'payment_status',
        'booked_at',
    )

    search_fields = (
        'booking_reference',
        'attendee__username',
        'event__title',
    )

    readonly_fields = (
        'booking_reference',
        'total_amount',
        'booked_at',
        'updated_at',
    )
