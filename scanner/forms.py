from django import forms
from .models import Passenger, BusRoute

class PassengerForm(forms.ModelForm):
    class Meta:
        model = Passenger
        fields = ['name', 'phone', 'travel_date', 'bus_route', 'seat_number']
        widgets = {
            'travel_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'bus_route': forms.Select(attrs={'class': 'form-control'}), # Render as select
            'seat_number': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 30}), # Input for seat number
        }
        labels = {
            'name': 'Full Name',
            'phone': 'Phone Number',
            'travel_date': 'Travel Date',
            'bus_route': 'Select Bus Route',
            'seat_number': 'Seat Number (1-30, Optional)',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Populate the bus_route field with available BusRoute objects
        self.fields['bus_route'].queryset = BusRoute.objects.all()
        self.fields['bus_route'].empty_label = "--- Select a Route ---" # Optional: add a default empty option