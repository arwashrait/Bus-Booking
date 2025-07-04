from django.contrib import admin

from .models import Passenger, BusRoute # Import BusRoute

admin.site.register(Passenger)
admin.site.register(BusRoute)

# @admin.register(Passenger)
# class PassengerAdmin(admin.ModelAdmin):
#     list_display = ['name', 'phone', 'travel_date', 'bus_route', 'seat_number', 'is_active', 'created_at']
#     list_filter = ['travel_date', 'bus_route', 'is_active', 'created_at']
#     search_fields = ['name', 'phone', 'bus_route']
#     readonly_fields = ['id', 'created_at', 'updated_at']
#     list_editable = ['is_active']
    
#     fieldsets = (
#         ('Passenger Information', {
#             'fields': ('id', 'name', 'phone')
#         }),
#         ('Travel Details', {
#             'fields': ('travel_date', 'bus_route', 'seat_number')
#         }),
#         ('Status', {
#             'fields': ('is_active',)
#         }),
#         ('Timestamps', {
#             'fields': ('created_at', 'updated_at'),
#             'classes': ('collapse',)
#         }),
#     )
