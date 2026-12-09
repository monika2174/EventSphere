
from django import forms
from .models import Event,Review


class EventForm(forms.ModelForm):

    class Meta:
        model = Event

        fields = [
            'title',
            'description',
            'category',
            'venue',
            'event_date',
            'start_time',
            'end_time',
            'capacity',
            'ticket_price',
            'image',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter event title',
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Describe your event',
            }),

            'category': forms.Select(attrs={
                'class': 'form-select',
            }),

            'venue': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter event venue',
            }),

            'event_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
            }),

            'start_time': forms.TimeInput(attrs={
                'class': 'form-control',
                'type': 'time',
            }),

            'end_time': forms.TimeInput(attrs={
                'class': 'form-control',
                'type': 'time',
            }),

            'capacity': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1,
            }),

            'ticket_price': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 0,
                'step': '0.01',
            }),

            'image': forms.ClearableFileInput(attrs={
                'class': 'form-control',
            }),
        }
class ReviewForm(forms.ModelForm):

    class Meta:
        model = Review
        fields = ['rating', 'comment']

        widgets = {
            'rating': forms.Select(attrs={
                'class': 'form-select',
            }),

            'comment': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Share your experience...',
            }),
        }

        labels = {
            'rating': 'Your Rating',
            'comment': 'Your Review',
        }
