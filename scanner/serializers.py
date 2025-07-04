from rest_framework import serializers
from .models import Passenger

class PassengerSerializer(serializers.ModelSerializer):
    qr_code = serializers.SerializerMethodField()
    qr_data_url = serializers.SerializerMethodField()
    
    class Meta:
        model = Passenger
        fields = ['id', 'name', 'phone', 'travel_date', 'bus_route', 'seat_number', 'is_active', 'qr_code', 'qr_data_url']
        read_only_fields = ['id', 'qr_code', 'qr_data_url']
    
    def get_qr_code(self, obj):
        """Return base64 encoded QR code"""
        return obj.generate_qr_code()
    
    def get_qr_data_url(self, obj):
        """Return QR code as data URL"""
        return obj.get_qr_data_url()

class PassengerCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Passenger
        fields = ['name', 'phone', 'travel_date', 'bus_route', 'seat_number']
