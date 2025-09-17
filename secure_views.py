# Secure Views for Rental Marketplace

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.utils.decorators import method_decorator
from django.views import View
from django.utils import timezone
from django.db import transaction
import json
import stripe

from .models import (
    Listing, Booking, BookingStatus, Message, MessageFlag, 
    PlatformWarning, UserProfile, EscrowTransaction
)
from .services import SecurePaymentService, PaymentWebhookHandler
from .forms import BookingForm, MessageForm

class SecureBookingView(View):
    """Secure booking creation with payment integration"""
    
    @method_decorator(login_required)
    def get(self, request, listing_id):
        listing = get_object_or_404(Listing, id=listing_id, is_active=True)
        
        # Check if user is verified for listings that require it
        if listing.requires_verification and not request.user.userprofile.is_verified:
            messages.error(request, "You must verify your account to book this item.")
            return redirect('verify_account')
        
        # Show protection warning
        PlatformWarning.create_warning(
            user=request.user,
            warning_type='booking_start'
        )
        
        form = BookingForm()
        context = {
            'listing': listing,
            'form': form,
            'owner_contact_masked': True,
            'protection_message': PlatformWarning.WARNING_MESSAGES['booking_start']
        }
        return render(request, 'bookings/secure_create.html', context)
    
    @method_decorator(login_required)
    def post(self, request, listing_id):
        listing = get_object_or_404(Listing, id=listing_id, is_active=True)
        form = BookingForm(request.POST)
        
        if form.is_valid():
            with transaction.atomic():
                # Create booking
                booking = form.save(commit=False)
                booking.listing = listing
                booking.renter = request.user
                booking.status = BookingStatus.PENDING
                
                # Calculate costs
                days = (booking.end_date - booking.start_date).days + 1
                booking.total_amount = listing.calculate_total_cost(days)
                booking.service_fee = booking.total_amount * 0.05
                booking.security_deposit = listing.security_deposit
                
                booking.save()
                
                # Create payment intent
                try:
                    service = SecurePaymentService()
                    payment_intent = service.create_payment_intent(booking)
                    
                    return redirect('booking_payment', booking_id=booking.id)
                    
                except Exception as e:
                    messages.error(request, f"Payment setup failed: {str(e)}")
                    booking.delete()
        
        context = {
            'listing': listing,
            'form': form,
            'owner_contact_masked': True
        }
        return render(request, 'bookings/secure_create.html', context)

class BookingPaymentView(View):
    """Handle secure payment processing"""
    
    @method_decorator(login_required)
    def get(self, request, booking_id):
        booking = get_object_or_404(Booking, id=booking_id, renter=request.user)
        
        if booking.status != BookingStatus.PAYMENT_REQUIRED:
            messages.error(request, "Payment not required for this booking.")
            return redirect('booking_detail', booking_id=booking.id)
        
        context = {
            'booking': booking,
            'stripe_public_key': settings.STRIPE_PUBLIC_KEY,
            'client_secret': self.get_payment_intent_secret(booking),
            'protection_warnings': self.get_protection_warnings()
        }
        return render(request, 'bookings/secure_payment.html', context)
    
    def get_payment_intent_secret(self, booking):
        """Get payment intent client secret"""
        if booking.stripe_payment_intent_id:
            intent = stripe.PaymentIntent.retrieve(booking.stripe_payment_intent_id)
            return intent.client_secret
        return None
    
    def get_protection_warnings(self):
        """Get protection warnings to display"""
        return [
            "🔒 Your payment is protected by our secure escrow system",
            "💰 Funds are held safely until rental completion",
            "⚠️ Never pay outside this platform - you'll lose all protection",
            "🛡️ 5% service fee includes full fraud protection"
        ]

class SecureMessagingView(View):
    """Secure messaging with content monitoring"""
    
    @method_decorator(login_required)
    def get(self, request, booking_id):
        booking = get_object_or_404(Booking, id=booking_id)
        
        # Check user permission
        if request.user not in [booking.renter, booking.listing.owner]:
            messages.error(request, "Access denied.")
            return redirect('home')
        
        messages_list = booking.messages.all().order_by('created_at')
        form = MessageForm()
        
        # Check if contact info can be shared
        can_share_contact = booking.can_share_contact_info
        
        context = {
            'booking': booking,
            'messages': messages_list,
            'form': form,
            'can_share_contact': can_share_contact,
            'owner_contact': self.get_contact_info(booking, request.user),
            'protection_reminder': self.get_protection_reminder(booking)
        }
        return render(request, 'bookings/secure_messaging.html', context)
    
    @method_decorator(login_required)
    def post(self, request, booking_id):
        booking = get_object_or_404(Booking, id=booking_id)
        
        if request.user not in [booking.renter, booking.listing.owner]:
            return JsonResponse({'error': 'Access denied'}, status=403)
        
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.booking = booking
            message.sender = request.user
            message.save()
            
            # Check for suspicious content
            if message.scan_content():
                self.handle_suspicious_message(message)
            
            return JsonResponse({
                'success': True,
                'message_id': message.id,
                'flagged': message.flag_status != MessageFlag.NONE
            })
        
        return JsonResponse({'error': 'Invalid message'}, status=400)
    
    def get_contact_info(self, booking, user):
        """Get contact information based on booking status"""
        if not booking.can_share_contact_info:
            return {
                'phone': booking.listing.owner.userprofile.get_masked_phone(),
                'address': booking.listing.owner.userprofile.get_masked_address(),
                'masked': True
            }
        
        owner_profile = booking.listing.owner.userprofile
        return {
            'phone': owner_profile.phone_number,
            'address': owner_profile.address,
            'masked': False
        }
    
    def get_protection_reminder(self, booking):
        """Get protection reminder based on booking status"""
        if booking.status == BookingStatus.PENDING:
            return "Complete payment to access owner contact details and full protection."
        elif booking.can_share_contact_info:
            return "Contact details are now available. Remember to keep all arrangements within Kiro."
        return "Payment required to proceed with booking."
    
    def handle_suspicious_message(self, message):
        """Handle suspicious message detection"""
        warning_type = {
            MessageFlag.CONTACT_SHARING: 'contact_sharing',
            MessageFlag.EXTERNAL_PAYMENT: 'external_payment',
            MessageFlag.BYPASS_ATTEMPT: 'bypass_attempt'
        }.get(message.flag_status, 'bypass_attempt')
        
        # Create warning for sender
        PlatformWarning.create_warning(
            user=message.sender,
            warning_type=warning_type,
            booking=message.booking
        )
        
        # Create system warning message
        Message.objects.create(
            booking=message.booking,
            sender=message.sender,  # Will be marked as system message
            content=PlatformWarning.WARNING_MESSAGES[warning_type],
            is_system_message=True
        )

class BookingCompletionView(View):
    """Handle booking completion and fund release"""
    
    @method_decorator(login_required)
    def get(self, request, booking_id):
        booking = get_object_or_404(Booking, id=booking_id)
        
        if request.user not in [booking.renter, booking.listing.owner]:
            messages.error(request, "Access denied.")
            return redirect('home')
        
        context = {
            'booking': booking,
            'is_owner': request.user == booking.listing.owner,
            'is_renter': request.user == booking.renter,
            'can_confirm': booking.status == BookingStatus.ACTIVE,
            'escrow_info': self.get_escrow_info(booking)
        }
        return render(request, 'bookings/completion.html', context)
    
    @method_decorator(login_required)
    @require_POST
    def post(self, request, booking_id):
        booking = get_object_or_404(Booking, id=booking_id)
        
        if request.user not in [booking.renter, booking.listing.owner]:
            return JsonResponse({'error': 'Access denied'}, status=403)
        
        if booking.status != BookingStatus.ACTIVE:
            return JsonResponse({'error': 'Booking not active'}, status=400)
        
        # Mark completion by user
        if request.user == booking.renter:
            booking.renter_confirmed_completion = True
        elif request.user == booking.listing.owner:
            booking.owner_confirmed_completion = True
        
        booking.save()
        
        # Check if both parties confirmed
        if booking.renter_confirmed_completion and booking.owner_confirmed_completion:
            booking.completion_confirmed_at = timezone.now()
            booking.status = BookingStatus.COMPLETED
            booking.save()
            
            # Release escrow funds
            try:
                service = SecurePaymentService()
                service.release_escrow_funds(booking)
                
                return JsonResponse({
                    'success': True,
                    'message': 'Booking completed and funds released!'
                })
            except Exception as e:
                return JsonResponse({
                    'error': f'Fund release failed: {str(e)}'
                }, status=500)
        
        return JsonResponse({
            'success': True,
            'message': 'Completion confirmed. Waiting for other party.'
        })
    
    def get_escrow_info(self, booking):
        """Get escrow transaction information"""
        try:
            escrow = booking.escrowtransaction
            return {
                'amount_held': escrow.amount_held,
                'service_fee': escrow.service_fee,
                'amount_to_owner': escrow.amount_to_owner,
                'can_release': escrow.can_release_funds()
            }
        except EscrowTransaction.DoesNotExist:
            return None

@csrf_exempt
def stripe_webhook(request):
    """Handle Stripe webhooks"""
    payload = request.body
    sig_header = request.META.get('HTTP_STRIPE_SIGNATURE')
    
    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, settings.STRIPE_WEBHOOK_SECRET
        )
    except ValueError:
        return JsonResponse({'error': 'Invalid payload'}, status=400)
    except stripe.error.SignatureVerificationError:
        return JsonResponse({'error': 'Invalid signature'}, status=400)
    
    # Handle the event
    if event['type'] == 'payment_intent.succeeded':
        PaymentWebhookHandler.handle_payment_succeeded(event)
    elif event['type'] == 'payment_intent.payment_failed':
        PaymentWebhookHandler.handle_payment_failed(event)
    
    return JsonResponse({'status': 'success'})

@login_required
def user_warnings(request):
    """Display user warnings and protection reminders"""
    warnings = PlatformWarning.objects.filter(
        user=request.user,
        acknowledged=False
    ).order_by('-created_at')
    
    context = {
        'warnings': warnings,
        'protection_tips': [
            "Always complete payments through Kiro's secure system",
            "Contact details are shared only after payment confirmation",
            "Our escrow system protects your money until rental completion",
            "Report suspicious behavior immediately",
            "Never share personal payment information in messages"
        ]
    }
    return render(request, 'users/warnings.html', context)

@login_required
@require_POST
def acknowledge_warning(request, warning_id):
    """Acknowledge a platform warning"""
    warning = get_object_or_404(PlatformWarning, id=warning_id, user=request.user)
    warning.acknowledged = True
    warning.save()
    
    return JsonResponse({'success': True})