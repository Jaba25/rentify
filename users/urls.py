from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    # Authentication
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.CustomLogoutView.as_view(), name='logout'),
    path('register/', views.RegisterView.as_view(), name='register'),
    
    # Profile management
    path('profile/', views.ProfileView.as_view(), name='profile'),
    path('profile/edit/', views.EditProfileView.as_view(), name='edit_profile'),
    path('profile/<int:pk>/', views.PublicProfileView.as_view(), name='public_profile'),
    
    # User dashboard sections
    path('my-listings/', views.MyListingsView.as_view(), name='my_listings'),
    path('my-bookings/', views.MyBookingsView.as_view(), name='my_bookings'),
    path('my-rentals/', views.MyRentalsView.as_view(), name='my_rentals'),
    path('earnings/', views.EarningsView.as_view(), name='earnings'),
    path('notifications/', views.NotificationListView.as_view(), name='notifications'),
    
    # Verification
    path('verification/', views.VerificationView.as_view(), name='verification'),
] 