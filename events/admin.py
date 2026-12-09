
from django.contrib import admin
from .models import Category, Event


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = ('id', 'name', 'description')
    search_fields = ('name',)


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'category',
        'organizer',
        'event_date',
        'venue',
        'ticket_price',
        'capacity',
        'status',
    )

    list_filter = ('status', 'category', 'event_date')

    search_fields = ('title', 'venue', 'organizer__username')

    prepopulated_fields = {'slug': ('title',)}

    readonly_fields = ('created_at', 'updated_at')

