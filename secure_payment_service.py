# Secure Payment Service for Rental Marketplace

import stripe
from django.conf import settings
from django.utils import timezone
from decimal import Decimal
from .models import Booking, EscrowTransaction, PlatformWarning
import logging

logger = logging.getLogger(__name__)

class SecurePaymentService:
    """Service class for handling secure payments and escrow"""
    
    def __init__(self):
        stripe.api_key = settings.STRIPE_SECRET_KEY
    
    def create_payment_intent(self, booking):
        """Create Stripe payment intent for booking"""
        try:
            # Calculate amounts
            total_amount = booking.total_amount
            amount_cents = int(total_amount * 100)  # Convert to cents
            
            # Create payment intent
            intent = stripe.PaymentIntent.create(
                amount=amount_cents,
                currency='gel',  # Georgian Lari
                metadata={
                    'booking_id': booking.id,
                    'renter_id': booking.renter.id,
                    'listing_id': booking.listing.id,
                    'type': 'rental_booking'
                },
                capture_method='manual',  # Manual capture for escrow
                description=f"Rental booking for {booking.listing.title}"
            )
            
            # Update booking with payment intent
            booking.stripe_payment_intent_id = intent.id
            booking.status = 'payment_required'
            booking.save()
            
            # Create warning about secure payment
            PlatformWarning.create_warning(
                user=booking.renter,
                warning_type='booking_start',
                booking=booking
            )
            
            return intent
            
        except stripe.error.StripeError as e:
            logger.error(f"Stripe error creating payment intent: {e}")
            raise Exception(f"Payment setup failed: {str(e)}")
    
    def confirm_payment(self, booking):
        """Confirm payment and move funds to escrow"""
        try:
            if not booking.stripe_payment_intent_id:
                raise Exception("No payment intent found")
            
            # Retrieve and confirm payment intent
            intent = stripe.PaymentIntent.retrieve(booking.stripe_payment_intent_id)
            
            if intent.status == 'requires_capture':
                # Capture the payment
                stripe.PaymentIntent.capture(booking.stripe_payment_intent_id)
                
                # Update booking status
                booking.status = 'paid'
                booking.payment_completed_at = timezone.now()
                booking.save()
                
                # Create escrow transaction
                self.create_escrow_transaction(booking)
                
                # Share contact information
                booking.share_contact_info()
                
                # Notify owner
                self.notify_owner_of_booking(booking)
                
                return True
            
            return False
            
        except stripe.error.StripeError as e:
            logger.error(f"Stripe error confirming payment: {e}")
            raise Exception(f"Payment confirmation failed: {str(e)}")
    
    def create_escrow_transaction(self, booking):
        """Create escrow transaction to hold funds"""
        escrow = EscrowTransaction.objects.create(
            booking=booking,
            amount_held=booking.total_amount - booking.service_fee
        )
        escrow.calculate_amounts()
        
        logger.info(f"Escrow created for booking {booking.id}: {escrow.amount_held} GEL held")
        return escrow
    
    def release_escrow_funds(self, booking):
        """Release escrow funds to owner after completion"""
        try:
            escrow = booking.escrowtransaction
            
            if not escrow.can_release_funds():
                raise Exception("Conditions not met for fund release")
            
            # Create Stripe transfer to owner
            owner_profile = booking.listing.owner.userprofile
            
            if not owner_profile.stripe_account_id:
                raise Exception("Owner has no connected Stripe account")
            
            transfer = stripe.Transfer.create(
                amount=int(escrow.amount_to_owner * 100),  # Convert to cents
                currency='gel',
                destination=owner_profile.stripe_account_id,
                metadata={
                    'booking_id': booking.id,
                    'escrow_id': escrow.id,
                    'type': 'rental_payout'
                }
            )
            
            # Update escrow record
            escrow.stripe_transfer_id = transfer.id
            escrow.released_at = timezone.now()
            escrow.release_reason = 'completed_rental'
            escrow.save()
            
            # Update booking status
            booking.status = 'completed'
            booking.save()
            
            logger.info(f"Funds released for booking {booking.id}: {escrow.amount_to_owner} GEL")
            return True
            
        except stripe.error.StripeError as e:
            logger.error(f"Stripe error releasing funds: {e}")
            raise Exception(f"Fund release failed: {str(e)}")
    
    def handle_dispute_refund(self, booking, refund_amount):
        """Handle refund in case of dispute"""
        try:
            if not booking.stripe_payment_intent_id:
                raise Exception("No payment intent found")
            
            # Create refund
            refund = stripe.Refund.create(
                payment_intent=booking.stripe_payment_intent_id,
                amount=int(refund_amount * 100),  # Convert to cents
                metadata={
                    'booking_id': booking.id,
                    'type': 'dispute_refund'
                }
            )
            
            # Update escrow if exists
            try:
                escrow = booking.escrowtransaction
                escrow.release_reason = 'dispute_refund'
                escrow.released_at = timezone.now()
                escrow.save()
            except EscrowTransaction.DoesNotExist:
                pass
            
            logger.info(f"Dispute refund processed for booking {booking.id}: {refund_amount} GEL")
            return refund
            
        except stripe.error.StripeError as e:
            logger.error(f"Stripe error processing refund: {e}")
            raise Exception(f"Refund failed: {str(e)}")
    
    def notify_owner_of_booking(self, booking):
        """Notify owner of new paid booking"""
        # This would integrate with your notification system
        # For now, we'll create a system message
        from .models import Message
        
        Message.objects.create(
            booking=booking,
            sender=booking.listing.owner,  # System message
            content=f"🎉 Great news! {booking.renter.get_full_name()} has booked your {booking.listing.title} "
                   f"from {booking.start_date} to {booking.end_date}. Payment confirmed and held in escrow. "
                   f"Contact details are now available.",
            is_system_message=True
        )

class PaymentWebhookHandler:
    """Handle Stripe webhooks for payment events"""
    
    @staticmethod
    def handle_payment_succeeded(event):
        """Handle successful payment webhook"""
        payment_intent = event['data']['object']
        booking_id = payment_intent['metadata'].get('booking_id')
        
        if booking_id:
            try:
                booking = Booking.objects.get(id=booking_id)
                service = SecurePaymentService()
                service.confirm_payment(booking)
                logger.info(f"Webhook: Payment confirmed for booking {booking_id}")
            except Booking.DoesNotExist:
                logger.error(f"Webhook: Booking {booking_id} not found")
    
    @staticmethod
    def handle_payment_failed(event):
        """Handle failed payment webhook"""
        payment_intent = event['data']['object']
        booking_id = payment_intent['metadata'].get('booking_id')
        
        if booking_id:
            try:
                booking = Booking.objects.get(id=booking_id)
                booking.status = 'payment_failed'
                booking.save()
                logger.info(f"Webhook: Payment failed for booking {booking_id}")
            except Booking.DoesNotExist:
                logger.error(f"Webhook: Booking {booking_id} not found")

# Usage example in views:
"""
from .services import SecurePaymentService

def create_booking_payment(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, renter=request.user)
    
    try:
        service = SecurePaymentService()
        payment_intent = service.create_payment_intent(booking)
        
        return JsonResponse({
            'client_secret': payment_intent.client_secret,
            'booking_id': booking.id
        })
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)
"""