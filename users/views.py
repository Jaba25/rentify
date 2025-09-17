from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import TemplateView, FormView, UpdateView, ListView
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib import messages
from django.db.models import Q, Count, Avg
from django.urls import reverse_lazy
from django.contrib.auth.models import User
from .models import UserProfile, Verification
from .forms import CustomUserCreationForm, UserProfileForm, VerificationForm
from listings.models import Listing
from bookings.models import Booking
from core.models import Notification


class CustomLoginView(LoginView):
    template_name = 'users/login.html'
    redirect_authenticated_user = True
    
    def get_success_url(self):
        return reverse_lazy('core:home')


class CustomLogoutView(LogoutView):
    next_page = reverse_lazy('core:home')


class RegisterView(FormView):
    template_name = 'users/register.html'
    form_class = CustomUserCreationForm
    success_url = reverse_lazy('core:home')
    
    def form_valid(self, form):
        user = form.save()
        # Create user profile
        UserProfile.objects.get_or_create(user=user)
        
        # Log the user in
        login(self.request, user)
        
        messages.success(
            self.request, 
            'Welcome to Kiro! Your account has been created successfully.'
        )
        return super().form_valid(form)


class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = 'users/profile.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        
        # Get or create user profile
        profile, created = UserProfile.objects.get_or_create(user=user)
        context['profile'] = profile
        
        # Get user statistics
        context['stats'] = {
            'total_listings': Listing.objects.filter(owner=user).count(),
            'active_listings': Listing.objects.filter(owner=user, status='active').count(),
            'total_bookings': Booking.objects.filter(renter=user).count(),
            'total_rentals': Booking.objects.filter(listing__owner=user).count(),
        }
        
        # Get recent bookings
        context['recent_bookings'] = Booking.objects.filter(
            renter=user
        ).select_related('listing').order_by('-created_at')[:5]
        
        # Get recent rentals (bookings of user's listings)
        context['recent_rentals'] = Booking.objects.filter(
            listing__owner=user
        ).select_related('listing', 'renter').order_by('-created_at')[:5]
        
        return context


class EditProfileView(LoginRequiredMixin, UpdateView):
    model = UserProfile
    form_class = UserProfileForm
    template_name = 'users/edit_profile.html'
    success_url = reverse_lazy('users:profile')
    
    def get_object(self):
        profile, created = UserProfile.objects.get_or_create(user=self.request.user)
        return profile
    
    def form_valid(self, form):
        messages.success(self.request, 'Your profile has been updated successfully!')
        return super().form_valid(form)


class MyListingsView(LoginRequiredMixin, ListView):
    template_name = 'users/my_listings.html'
    context_object_name = 'listings'
    paginate_by = 12
    
    def get_queryset(self):
        return Listing.objects.filter(
            owner=self.request.user
        ).prefetch_related('images').order_by('-created_at')


class MyBookingsView(LoginRequiredMixin, ListView):
    template_name = 'users/my_bookings.html'
    context_object_name = 'bookings'
    paginate_by = 10
    
    def get_queryset(self):
        status_filter = self.request.GET.get('status', 'all')
        queryset = Booking.objects.filter(
            renter=self.request.user
        ).select_related('listing').order_by('-created_at')
        
        if status_filter != 'all':
            queryset = queryset.filter(status=status_filter)
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['status_filter'] = self.request.GET.get('status', 'all')
        context['status_choices'] = Booking.STATUS_CHOICES
        return context


class MyRentalsView(LoginRequiredMixin, ListView):
    template_name = 'users/my_rentals.html'
    context_object_name = 'bookings'
    paginate_by = 10
    
    def get_queryset(self):
        status_filter = self.request.GET.get('status', 'all')
        queryset = Booking.objects.filter(
            listing__owner=self.request.user
        ).select_related('listing', 'renter').order_by('-created_at')
        
        if status_filter != 'all':
            queryset = queryset.filter(status=status_filter)
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['status_filter'] = self.request.GET.get('status', 'all')
        context['status_choices'] = Booking.STATUS_CHOICES
        return context


class EarningsView(LoginRequiredMixin, TemplateView):
    template_name = 'users/earnings.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        
        # Calculate earnings from completed bookings
        completed_bookings = Booking.objects.filter(
            listing__owner=user,
            status='completed'
        ).select_related('listing')
        
        total_earnings = sum(booking.total_amount for booking in completed_bookings)
        pending_earnings = sum(
            booking.total_amount for booking in Booking.objects.filter(
                listing__owner=user,
                status__in=['confirmed', 'active']
            )
        )
        
        context['earnings'] = {
            'total': total_earnings,
            'pending': pending_earnings,
            'this_month': 0,  # TODO: Calculate monthly earnings
            'booking_count': completed_bookings.count(),
        }
        
        context['recent_earnings'] = completed_bookings.order_by('-end_date')[:10]
        
        return context


class VerificationView(LoginRequiredMixin, FormView):
    template_name = 'users/verification.html'
    form_class = VerificationForm
    success_url = reverse_lazy('users:verification')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['verifications'] = Verification.objects.filter(
            user=self.request.user
        ).order_by('-submitted_at')
        return context
    
    def form_valid(self, form):
        verification = form.save(commit=False)
        verification.user = self.request.user
        verification.save()
        
        messages.success(
            self.request,
            'Your verification request has been submitted successfully! '
            'We will review it within 24-48 hours.'
        )
        return super().form_valid(form)


class PublicProfileView(TemplateView):
    template_name = 'users/public_profile.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = get_object_or_404(User, pk=self.kwargs['pk'])
        
        profile, created = UserProfile.objects.get_or_create(user=user)
        context['profile_user'] = user
        context['profile'] = profile
        
        # Get user's active listings
        context['listings'] = Listing.objects.filter(
            owner=user,
            status='active'
        ).prefetch_related('images')[:12]
        
        # Get user statistics
        context['stats'] = {
            'total_listings': Listing.objects.filter(owner=user, status='active').count(),
            'member_since': user.date_joined,
            'verified': profile.is_verified,
        }
        
        return context


class NotificationListView(LoginRequiredMixin, ListView):
    model = Notification
    template_name = 'users/notifications.html'
    context_object_name = 'notifications'
    paginate_by = 20
    
    def get_queryset(self):
        return Notification.objects.filter(
            recipient=self.request.user
        ).order_by('-created_at') 