from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import DetailView, CreateView, UpdateView, ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.http import JsonResponse
from django.urls import reverse_lazy, reverse
from django.utils import timezone
from django.utils.translation import gettext as _
from datetime import datetime, timedelta
from .models import Booking, BookingMessage
from .forms import BookingForm, BookingMessageForm
from listings.models import Listing


class CreateBookingView(LoginRequiredMixin, CreateView):
    model = Booking
    form_class = BookingForm
    template_name = 'bookings/create.html'
    
    def dispatch(self, request, *args, **kwargs):
        slug = kwargs.get('slug')
        if not slug or slug == '-1':
            messages.error(request, _('Invalid listing. Please try again.'))
            return redirect('listings:browse')
        
        try:
            self.listing = get_object_or_404(Listing, slug=slug)
        except:
            messages.error(request, _('Listing not found. Please try again.'))
            return redirect('listings:browse')
            
        return super().dispatch(request, *args, **kwargs)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['listing'] = self.listing
        return context
    
    def form_valid(self, form):
        try:
            # Check if listing is available for selected dates
            start_date = form.cleaned_data['start_date']
            end_date = form.cleaned_data['end_date']
            
            if not hasattr(self, 'listing') or not self.listing:
                messages.error(self.request, _('Listing not found'))
                return redirect('listings:browse')
            
            if not self.listing.is_available(start_date, end_date):
                messages.error(
                    self.request,
                    _('Selected dates are not available')
                )
                return self.form_invalid(form)
            
            # Set booking details BEFORE saving
            booking = form.save(commit=False)
            booking.listing = self.listing
            booking.renter = self.request.user
            booking.daily_rate = self.listing.price_per_day
            booking.delivery_fee = getattr(self.listing, 'delivery_fee', 0)
            booking.security_deposit = self.listing.security_deposit
            
            # Calculate total
            booking.calculate_total()
            
            # Save the booking
            booking.save()
            
            # Set the form instance for success URL
            form.instance = booking
            
            # Send notification to owner (only if notification system exists)
            try:
                from core.models import create_notification
                create_notification(
                    recipient=self.listing.owner,
                    notification_type='booking_request',
                    title=f'New booking request for {self.listing.title}',
                    message=f'{self.request.user.get_full_name() or self.request.user.username} has requested to rent your item from {start_date} to {end_date}.',
                    booking=booking,
                    listing=self.listing,
                    action_url=booking.get_absolute_url()
                )
            except ImportError:
                # Notification system not available, skip
                pass
            
            messages.success(
                self.request,
                _('Booking request sent')
            )
            
            return redirect(booking.get_absolute_url())
            
        except Exception as e:
            messages.error(self.request, _('Booking failed'))
            return self.form_invalid(form)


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
        
        # Check if user has already reviewed this listing
        if self.request.user.is_authenticated:
            from listings.models import Review
            context['user_has_reviewed'] = Review.objects.filter(
                listing=self.object.listing,
                reviewer=self.request.user
            ).exists()
        else:
            context['user_has_reviewed'] = False
        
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


def add_booking_message(request, booking_pk):
    """Simple function-based view to handle booking messages"""
    booking = get_object_or_404(Booking, pk=booking_pk)
    
    # Check if user is involved in this booking
    if (request.user != booking.renter and 
        request.user != booking.listing.owner):
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({
                'success': False,
                'message': 'You are not authorized to access this booking.'
            }, status=403)
        return redirect('core:home')
    
    if request.method == 'POST':
        form = BookingMessageForm(request.POST)
        if form.is_valid():
            message_text = form.cleaned_data['message'].strip()
            
            # Check for duplicate messages more strictly
            from django.utils import timezone
            five_seconds_ago = timezone.now() - timezone.timedelta(seconds=5)
            
            duplicate_exists = BookingMessage.objects.filter(
                booking=booking,
                sender=request.user,
                message=message_text,
                created_at__gte=five_seconds_ago
            ).exists()
            
            if duplicate_exists:
                if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                    return JsonResponse({
                        'success': False,
                        'message': 'Duplicate message detected. Please wait before sending again.'
                    })
                return redirect('bookings:detail', pk=booking.pk)
            
            try:
                # Save the message
                message_obj = form.save(commit=False)
                message_obj.booking = booking
                message_obj.sender = request.user
                message_obj.save()
                
                # Handle AJAX requests - return success without Django messages
                if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                    return JsonResponse({
                        'success': True,
                        'message_id': message_obj.id,
                        'sender_name': request.user.first_name or request.user.username,
                        'message_text': message_obj.message,
                        'created_at': message_obj.created_at.strftime('%b %d, %H:%M')
                    })
                
                # For non-AJAX requests, redirect without messages
                return redirect('bookings:detail', pk=booking.pk)
                
            except Exception as e:
                # Handle any errors
                if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                    return JsonResponse({
                        'success': False,
                        'message': 'Error sending message. Please try again.'
                    }, status=500)
                
                return redirect('bookings:detail', pk=booking.pk)
        else:
            # Form is invalid
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({
                    'success': False,
                    'message': 'Please enter a valid message.',
                    'errors': form.errors
                }, status=400)
    
    # For GET requests or form errors, redirect to booking detail
    return redirect('bookings:detail', pk=booking.pk)


def get_booking_messages(request, booking_pk):
    """API endpoint to get all messages for a booking"""
    booking = get_object_or_404(Booking, pk=booking_pk)
    
    # Check if user is involved in this booking
    if (request.user != booking.renter and 
        request.user != booking.listing.owner):
        return JsonResponse({
            'success': False,
            'message': 'You are not authorized to access this booking.'
        }, status=403)
    
    # Get all messages for this booking
    messages_query = booking.messages.all().order_by('created_at')
    
    messages_data = []
    for message in messages_query:
        messages_data.append({
            'id': message.id,
            'sender_name': message.sender.first_name or message.sender.username,
            'message_text': message.message,
            'created_at': message.created_at.strftime('%b %d, %H:%M'),
            'is_current_user': message.sender == request.user
        })
    
    return JsonResponse({
        'success': True,
        'messages': messages_data
    })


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
        
        # Send notification to renter
        from core.models import create_notification
        create_notification(
            recipient=booking.renter,
            notification_type='booking_approved',
            title=f'Your booking request has been approved!',
            message=f'Great news! Your booking request for {booking.listing.title} has been approved. You can now coordinate pickup/delivery details.',
            booking=booking,
            listing=booking.listing,
            action_url=booking.get_absolute_url()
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
        
        # Calculate pricing if available (security deposit is included, not added)
        total_days = (end_date - start_date).days + 1
        subtotal = listing.price_per_day * total_days
        base_amount = subtotal + listing.delivery_fee
        service_fee = base_amount * 0.05
        total = base_amount + service_fee  # Security deposit is included in total, not added
        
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


def listing_availability(request, listing_id):
    """API endpoint to get listing availability data for calendar"""
    try:
        listing = Listing.objects.get(id=listing_id)
        
        # Get all confirmed and active bookings for this listing
        bookings = Booking.objects.filter(
            listing=listing,
            status__in=['confirmed', 'active']
        ).values('start_date', 'end_date')
        
        # Generate list of booked dates
        booked_dates = []
        for booking in bookings:
            current_date = booking['start_date']
            while current_date <= booking['end_date']:
                booked_dates.append(current_date.isoformat())
                current_date += timedelta(days=1)
        
        return JsonResponse({
            'booked_dates': booked_dates,
            'listing_id': listing_id
        })
        
    except Listing.DoesNotExist:
        return JsonResponse({'error': 'Listing not found'}, status=404) 