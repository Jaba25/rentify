from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import DetailView, CreateView, UpdateView, ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.http import JsonResponse
from django.urls import reverse_lazy
from django.utils import timezone
from datetime import datetime, timedelta
from .models import Booking, BookingMessage
from .forms import BookingForm, BookingMessageForm
from listings.models import Listing


class CreateBookingView(LoginRequiredMixin, CreateView):
    model = Booking
    form_class = BookingForm
    template_name = 'bookings/create.html'
    
    def dispatch(self, request, *args, **kwargs):
        self.listing = get_object_or_404(Listing, slug=kwargs['slug'])
        return super().dispatch(request, *args, **kwargs)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['listing'] = self.listing
        return context
    
    def form_valid(self, form):
        # Check if listing is available for selected dates
        start_date = form.cleaned_data['start_date']
        end_date = form.cleaned_data['end_date']
        
        if not self.listing.is_available(start_date, end_date):
            messages.error(
                self.request,
                'Sorry, this item is not available for the selected dates.'
            )
            return self.form_invalid(form)
        
        # Set booking details
        form.instance.listing = self.listing
        form.instance.renter = self.request.user
        form.instance.daily_rate = self.listing.price_per_day
        form.instance.delivery_fee = self.listing.delivery_fee
        form.instance.security_deposit = self.listing.security_deposit
        
        # Calculate total
        form.instance.calculate_total()
        
        response = super().form_valid(form)
        
        messages.success(
            self.request,
            'Your booking request has been sent! The owner will review it shortly.'
        )
        
        return response


class BookingDetailView(LoginRequiredMixin, DetailView):
    model = Booking
    template_name = 'bookings/detail.html'
    context_object_name = 'booking'
    
    def get_queryset(self):
        # Users can only see their own bookings or bookings for their listings
        from django.db.models import Q
        return Booking.objects.filter(
            Q(renter=self.request.user) | 
            Q(listing__owner=self.request.user)
        )
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Add messages
        context['messages'] = self.object.messages.all().order_by('created_at')
        
        # Add message form
        context['message_form'] = BookingMessageForm()
        
        # Check if user can take actions
        context['can_approve'] = (
            self.request.user == self.object.listing.owner and 
            self.object.status == 'pending'
        )
        context['can_cancel'] = self.object.can_cancel()
        
        return context


class UpdateBookingStatusView(LoginRequiredMixin, UpdateView):
    model = Booking
    fields = ['status']
    
    def get_queryset(self):
        # Only listing owners can update booking status
        return Booking.objects.filter(listing__owner=self.request.user)
    
    def form_valid(self, form):
        old_status = self.object.status
        new_status = form.cleaned_data['status']
        
        # Add status change message
        BookingMessage.objects.create(
            booking=self.object,
            sender=self.request.user,
            message=f"Booking status changed from {old_status} to {new_status}"
        )
        
        messages.success(
            self.request,
            f'Booking status updated to {new_status}.'
        )
        
        return super().form_valid(form)


class AddBookingMessageView(LoginRequiredMixin, CreateView):
    model = BookingMessage
    form_class = BookingMessageForm
    
    def dispatch(self, request, *args, **kwargs):
        self.booking = get_object_or_404(Booking, pk=kwargs['booking_pk'])
        
        # Check if user is involved in this booking
        if (request.user != self.booking.renter and 
            request.user != self.booking.listing.owner):
            messages.error(request, 'You are not authorized to access this booking.')
            return redirect('core:home')
        
        return super().dispatch(request, *args, **kwargs)
    
    def form_valid(self, form):
        form.instance.booking = self.booking
        form.instance.sender = self.request.user
        
        response = super().form_valid(form)
        
        if self.request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({
                'success': True,
                'message': 'Message sent successfully!'
            })
        
        messages.success(self.request, 'Message sent successfully!')
        return redirect('bookings:detail', pk=self.booking.pk)


def approve_booking(request, pk):
    """Approve a booking request"""
    if request.method == 'POST':
        booking = get_object_or_404(
            Booking, 
            pk=pk, 
            listing__owner=request.user,
            status='pending'
        )
        
        booking.status = 'confirmed'
        booking.save()
        
        # Add message
        BookingMessage.objects.create(
            booking=booking,
            sender=request.user,
            message="Booking request approved! Please coordinate pickup/delivery details."
        )
        
        messages.success(request, 'Booking approved successfully!')
        
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'success': True})
    
    return redirect('bookings:detail', pk=pk)


def cancel_booking(request, pk):
    """Cancel a booking"""
    if request.method == 'POST':
        booking = get_object_or_404(Booking, pk=pk)
        
        # Check permissions
        if (request.user != booking.renter and 
            request.user != booking.listing.owner):
            messages.error(request, 'You are not authorized to cancel this booking.')
            return redirect('core:home')
        
        if not booking.can_cancel():
            messages.error(request, 'This booking cannot be cancelled.')
            return redirect('bookings:detail', pk=pk)
        
        booking.status = 'cancelled'
        booking.save()
        
        # Add message
        BookingMessage.objects.create(
            booking=booking,
            sender=request.user,
            message=f"Booking cancelled by {request.user.get_full_name() or request.user.username}"
        )
        
        messages.success(request, 'Booking cancelled successfully!')
        
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'success': True})
    
    return redirect('bookings:detail', pk=pk)


def check_availability(request):
    """AJAX endpoint to check listing availability"""
    listing_id = request.GET.get('listing_id')
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    
    if not all([listing_id, start_date, end_date]):
        return JsonResponse({'error': 'Missing parameters'}, status=400)
    
    try:
        listing = Listing.objects.get(id=listing_id)
        start_date = datetime.strptime(start_date, '%Y-%m-%d').date()
        end_date = datetime.strptime(end_date, '%Y-%m-%d').date()
        
        available = listing.is_available(start_date, end_date)
        
        # Calculate pricing if available
        total_days = (end_date - start_date).days + 1
        subtotal = listing.price_per_day * total_days
        service_fee = subtotal * 0.05
        total = subtotal + listing.delivery_fee + listing.security_deposit + service_fee
        
        return JsonResponse({
            'available': available,
            'pricing': {
                'daily_rate': float(listing.price_per_day),
                'total_days': total_days,
                'subtotal': float(subtotal),
                'delivery_fee': float(listing.delivery_fee),
                'security_deposit': float(listing.security_deposit),
                'service_fee': float(service_fee),
                'total': float(total)
            } if available else None
        })
        
    except (Listing.DoesNotExist, ValueError) as e:
        return JsonResponse({'error': 'Invalid parameters'}, status=400) 