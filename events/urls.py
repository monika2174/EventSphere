
from django.urls import path
from . import views

app_name = 'events'

urlpatterns = [
    path('', views.home, name='home'),

    path('event/create/', views.create_event, name='create_event'),

    path('my-events/', views.my_events, name='my_events'),

    path('event/<slug:slug>/edit/', views.edit_event, name='edit_event'),

    path('event/<slug:slug>/delete/', views.delete_event, name='delete_event'),

    path('event/<slug:slug>/', views.event_detail, name='event_detail'),
]
