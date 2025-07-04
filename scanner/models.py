import uuid
import qrcode
import io
import base64
from django.db import models
from django.utils import timezone
from django.core.exceptions import ValidationError
from PIL import Image

def validate_future_date(value):
    """Validator to ensure date is not in the past"""
    if value < timezone.now().date():
        raise ValidationError(
            'Travel date cannot be in the past. Please select today or a future date.',
            code='past_date'
        )

def validate_seat_number_range(value):
    """Validator to ensure seat number is between 1 and 30 (inclusive)"""
    if value is not None and not (1 <= value <= 30):
        raise ValidationError(
            'Seat number must be a number between 1 and 30.',
            code='invalid_seat_range'
        )

class BusRoute(models.Model):
    """Model to define available bus routes."""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name

class Passenger(models.Model):
    # Use UUID as primary key for QR codes
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    travel_date = models.DateField(validators=[validate_future_date])
    # Changed from CharField to ForeignKey to BusRoute
    bus_route = models.ForeignKey(BusRoute, on_delete=models.SET_NULL, null=True, blank=True)
    # Changed seat_number to IntegerField for easier validation, but kept blank/null
    seat_number = models.IntegerField(
        blank=True,
        null=True,
        validators=[validate_seat_number_range] # Apply range validation
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def clean(self):
        """Additional model-level validation, including uniqueness for seat number."""
        super().clean()

        errors = {}

        # 1. Validate travel date
        if self.travel_date and self.travel_date < timezone.now().date():
            errors['travel_date'] = 'Travel date cannot be in the past. Please select today or a future date.'

        # 2. Validate unique seat number per route and date
        if self.seat_number is not None and self.bus_route and self.travel_date:
            # Query for existing passengers with the same route, date, and seat, excluding self
            query = Passenger.objects.filter(
                bus_route=self.bus_route,
                travel_date=self.travel_date,
                seat_number=self.seat_number
            )
            if self.pk: # If updating an existing passenger
                query = query.exclude(pk=self.pk)

            if query.exists():
                errors['seat_number'] = f'Seat {self.seat_number} on {self.bus_route.name} for {self.travel_date} is already taken. Please choose another seat.'
        
        # Raise all collected errors
        if errors:
            raise ValidationError(errors)

    def save(self, *args, **kwargs):
        """Override save to call clean validation"""
        self.clean() # Call full validation before saving
        super().save(*args, **kwargs)

    def __str__(self):
        # Access the name of the related BusRoute object
        return f"{self.name} - {self.travel_date} ({self.bus_route.name if self.bus_route else 'N/A'})"

    def is_valid_for_today(self):
        """Check if passenger can board today"""
        today = timezone.now().date()
        return self.travel_date == today and self.is_active

    def generate_qr_code(self):
        """Generate QR code for this passenger"""
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )

        qr.add_data(str(self.id))
        qr.make(fit=True)

        qr_image = qr.make_image(fill_color="black", back_color="white")

        buffer = io.BytesIO()
        qr_image.save(buffer, format='PNG')
        qr_code_base64 = base64.b64encode(buffer.getvalue()).decode()

        return qr_code_base64

    def get_qr_data_url(self):
        # This method assumes generate_qr_code returns a base64 encoded string
        # It's good practice to provide the full data URL scheme here.
        return f"data:image/png;base64,{self.generate_qr_code()}"