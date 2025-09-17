from django.urls import path
from . import views

app_name = 'bookings'

urlpatterns = [
    # Booking management
    path('create/<slug:slug>/', views.CreateBookingView.as_view(), name='create'),
    path('<int:pk>/', views.BookingDetailView.as_view(), name='detail'),
    path('<int:pk>/update-status/', views.UpdateBookingStatusView.as_view(), name='update_status'),
    
    # Booking actions
    path('<int:pk>/approve/', views.approve_booking, name='approve'),
    path('<int:pk>/cancel/', views.cancel_booking, name='cancel'),
    
    # Messaging
    path('<int:booking_pk>/message/', views.add_booking_message, name='add_message'),
    path('<int:booking_pk>/messages/', views.get_booking_messages, name='get_messages'),
    
    # AJAX endpoints
    path('api/check-availability/', views.check_availability, name='check_availability'),
    path('api/availability/<int:listing_id>/', views.listing_availability, name='listing_availability'),
] 