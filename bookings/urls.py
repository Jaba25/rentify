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
    path('<int:booking_pk>/message/', views.AddBookingMessageView.as_view(), name='add_message'),
    
    # AJAX endpoints
    path('api/check-availability/', views.check_availability, name='check_availability'),
] 