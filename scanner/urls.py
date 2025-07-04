from django.urls import path
from . import views

app_name = 'scanner' # IMPORTANT: Add this for namespacing your URLs

urlpatterns = [
    path('scan/', views.scan_qr, name='scan_qr'),
    path('scan/process/', views.process_qr_scan, name='process_qr_scan'), # Added this for QR scan processing
    path('register/', views.register_passenger, name='register_passenger'),
    path('passengers/', views.passenger_list, name='passenger_list'),
    path('', views.dashboard, name='dashboard'), # This makes the dashboard the root of your scanner app
    path('passenger/<uuid:passenger_id>/success/', views.passenger_success, name='passenger_success'), # Renamed for clarity
    path('passenger/<uuid:pk>/', views.passenger_detail, name='passenger_detail'), # Changed <int:pk> to <uuid:pk> if passenger ID is UUID
]