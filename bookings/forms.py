
from django import forms
from .models import Booking


class BookingForm(forms.ModelForm):

    class Meta:
        model = Booking
        fields = ['ticket_quantity']

        widgets = {
            'ticket_quantity': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1,
                'placeholder': 'Enter number of tickets',
            }),
        }

        labels = {
            'ticket_quantity': 'Number of Tickets',
        }

    def clean_ticket_quantity(self):
        quantity = self.cleaned_data['ticket_quantity']

        if quantity < 1:
            raise forms.ValidationError(
                'You must book at least one ticket.'
            )

        return quantity
