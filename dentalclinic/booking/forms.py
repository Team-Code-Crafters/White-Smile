from django import forms
from .models import Appointment

class AppointmentForm(forms.ModelForm):
    date = forms.DateField(
        widget=forms.DateInput(
            attrs={
                'type': 'date',
                'class': 'form-control',
                'placeholder': 'Select a date',
            },
            format='%Y-%m-%d',
        ),
        input_formats=['%Y-%m-%d'],
    )

    time = forms.TimeField(
        widget=forms.TimeInput(
            attrs={
                'type': 'time',
                'class': 'form-control',
                'placeholder': 'Select time (HH:MM)',
            },
            format='%H:%M',
        ),
        input_formats=['%H:%M'],
    )

    class Meta:
        model = Appointment
        fields = ['name', 'email', 'phone', 'service', 'date', 'time', 'message']
