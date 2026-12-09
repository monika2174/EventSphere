
from django.urls import path
from . import views

app_name = 'bookings'

urlpatterns = [

    path(
        'event/<slug:slug>/book/',
        views.create_booking,
        name='create_booking'
    ),

    path(
        'success/<uuid:reference>/',
        views.booking_success,
        name='booking_success'
    ),

    path(
        'my-bookings/',
        views.my_bookings,
        name='my_bookings'
    ),

    path(
        'cancel/<uuid:reference>/',
        views.cancel_booking,
        name='cancel_booking'
    ),

    path(
        'organizer-bookings/',
        views.organizer_bookings,
        name='organizer_bookings'
    ),

    path(
        'update-status/<uuid:reference>/<str:action>/',
        views.update_booking_status,
        name='update_booking_status'
    ),
path(
    'organizer-analytics/',
    views.organizer_analytics,
    name='organizer_analytics'
),
]
