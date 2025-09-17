# Enhanced Django Models for Secure Rental Marketplace

from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone
from decimal import Decimal
import re

class UserProfile(models.Model):
    """Extended user profile with verification and security features"""
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    is_verified = models.BooleanField(default=False)
    verification_document = models.FileField(upload_to='verification/', blank=True)
    stripe_customer_id = models.CharField(max_length=100, blank=True)
    stripe_account_id = models.CharField(max_length=100, blank=True)  # For payouts
    trust_score = models.IntegerField(default=100, validators=[MinValueValidator(0), MaxValueValidator(100)])
    warning_count = models.IntegerField(default=0)
    is_suspended = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def get_masked_phone(self):
        """Return masked phone number for non-verified interactions"""
        if not self.phone_number:
            return "Not provided"
        return f"{self.phone_number[:3]}***{self.phone_number[-2:]}"
    
    def get_masked_address(self):
        """Return masked address for non-verified interactions"""
        if not self.address:
            return "Address will be shared after booking confirmation"
        # Show only city/area, hide specific address
        parts = self.address.split(',')
        if len(parts) > 1:
            return f"Near {parts[-2].strip()}, {parts[-1].strip()}"
        return "Location will be shared after booking confirmation"

class Listing(models.Model):
    """Enhanced listing model with security features"""
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='listings')
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=100)
    daily_price = models.DecimalField(max_digits=10, decimal_places=2)
    security_deposit = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    is_active = models.BooleanField(default=True)
    requires_verification = models.BooleanField(default=True)
    auto_approve = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def calculate_total_cost(self, days, include_service_fee=True):
        """Calculate total cost including service fee"""
        subtotal = self.daily_price * days + self.security_deposit
        if include_service_fee:
            service_fee = subtotal * Decimal('0.05')  # 5% service fee
            return subtotal + service_fee
        return subtotal

class BookingStatus(models.TextChoices):
    PENDING = 'pending', 'Pending'
    PAYMENT_REQUIRED = 'payment_required', 'Payment Required'
    PAID = 'paid', 'Paid'
    CONFIRMED = 'confirmed', 'Confirmed'
    ACTIVE = 'active', 'Active'
    COMPLETED = 'completed', 'Completed'
    CANCELLED = 'cancelled', 'Cancelled'
    DISPUTED = 'disputed', 'Disputed'

class Booking(models.Model):
    """Secure booking model with payment integration"""
    listing = models.ForeignKey(Listing, on_delete=models.CASCADE)
    renter = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=20, choices=BookingStatus.choices, default=BookingStatus.PENDING)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    service_fee = models.DecimalField(max_digits=10, decimal_places=2)
    security_deposit = models.DecimalField(max_digits=10, decimal_places=2)
    special_instructions = models.TextField(blank=True)
    
    # Payment tracking
    stripe_payment_intent_id = models.CharField(max_length=200, blank=True)
    payment_completed_at = models.DateTimeField(null=True, blank=True)
    
    # Contact information sharing
    contact_shared_at = models.DateTimeField(null=True, blank=True)
    
    # Completion tracking
    renter_confirmed_completion = models.BooleanField(default=False)
    owner_confirmed_completion = models.BooleanField(default=False)
    completion_confirmed_at = models.DateTimeField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    @property
    def days(self):
        return (self.end_date - self.start_date).days + 1
    
    @property
    def can_share_contact_info(self):
        """Check if contact information can be shared"""
        return self.status in [BookingStatus.PAID, BookingStatus.CONFIRMED, BookingStatus.ACTIVE]
    
    def share_contact_info(self):
        """Mark contact information as shared"""
        if self.can_share_contact_info and not self.contact_shared_at:
            self.contact_shared_at = timezone.now()
            self.save()

class EscrowTransaction(models.Model):
    """Escrow system for secure payments"""
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE)
    amount_held = models.DecimalField(max_digits=10, decimal_places=2)
    service_fee = models.DecimalField(max_digits=10, decimal_places=2)
    amount_to_owner = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Stripe tracking
    stripe_transfer_id = models.CharField(max_length=200, blank=True)
    
    # Release tracking
    released_at = models.DateTimeField(null=True, blank=True)
    release_reason = models.CharField(max_length=100, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    def calculate_amounts(self):
        """Calculate service fee and owner payout"""
        self.service_fee = self.amount_held * Decimal('0.05')
        self.amount_to_owner = self.amount_held - self.service_fee
        self.save()
    
    def can_release_funds(self):
        """Check if funds can be released"""
        return (
            self.booking.status == BookingStatus.COMPLETED and
            self.booking.renter_confirmed_completion and
            self.booking.owner_confirmed_completion and
            not self.released_at
        )

class MessageFlag(models.TextChoices):
    NONE = 'none', 'None'
    SUSPICIOUS = 'suspicious', 'Suspicious'
    BYPASS_ATTEMPT = 'bypass_attempt', 'Bypass Attempt'
    CONTACT_SHARING = 'contact_sharing', 'Contact Sharing'
    EXTERNAL_PAYMENT = 'external_payment', 'External Payment'

class Message(models.Model):
    """Enhanced messaging system with content monitoring"""
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    flag_status = models.CharField(max_length=20, choices=MessageFlag.choices, default=MessageFlag.NONE)
    is_system_message = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    # Suspicious patterns to detect
    SUSPICIOUS_PATTERNS = [
        r'\b(call me|phone me|ring me)\b',
        r'\b(cash|cash payment|pay cash)\b',
        r'\b(telegram|whatsapp|viber)\b',
        r'\b(outside deal|bypass|direct payment)\b',
        r'\b(meet outside|skip platform)\b',
        r'\b(\+995|599|555|577|568|511|514|558)\b',  # Georgian phone patterns
        r'\b(bank transfer|wire transfer)\b',
        r'\b(paypal|venmo|cashapp)\b',
    ]
    
    def scan_content(self):
        """Scan message content for suspicious patterns"""
        content_lower = self.content.lower()
        
        for pattern in self.SUSPICIOUS_PATTERNS:
            if re.search(pattern, content_lower):
                if 'call me' in content_lower or 'phone' in content_lower:
                    self.flag_status = MessageFlag.CONTACT_SHARING
                elif 'cash' in content_lower or 'bank transfer' in content_lower:
                    self.flag_status = MessageFlag.EXTERNAL_PAYMENT
                elif 'bypass' in content_lower or 'outside' in content_lower:
                    self.flag_status = MessageFlag.BYPASS_ATTEMPT
                else:
                    self.flag_status = MessageFlag.SUSPICIOUS
                
                self.save()
                return True
        
        return False
    
    def save(self, *args, **kwargs):
        """Override save to scan content automatically"""
        super().save(*args, **kwargs)
        if not self.is_system_message and self.flag_status == MessageFlag.NONE:
            self.scan_content()

class PlatformWarning(models.Model):
    """System for tracking and managing platform warnings"""
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    warning_type = models.CharField(max_length=50)
    message = models.TextField()
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, null=True, blank=True)
    acknowledged = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    WARNING_MESSAGES = {
        'bypass_attempt': "⚠️ IMPORTANT: Do not arrange deals outside Kiro. You lose all protection if you bypass our secure payment system.",
        'contact_sharing': "⚠️ REMINDER: Share contact details only after booking confirmation. This protects both parties.",
        'external_payment': "⚠️ WARNING: Never accept payments outside Kiro. Our escrow system protects your money.",
        'registration': "🛡️ PROTECTION NOTICE: Always use Kiro's secure payment system. Outside deals void all protections.",
        'booking_start': "🔒 SECURITY: Your payment is protected by our escrow system. Never pay outside the platform.",
    }
    
    @classmethod
    def create_warning(cls, user, warning_type, booking=None):
        """Create a new warning for a user"""
        message = cls.WARNING_MESSAGES.get(warning_type, "Please follow platform guidelines.")
        
        warning = cls.objects.create(
            user=user,
            warning_type=warning_type,
            message=message,
            booking=booking
        )
        
        # Update user's warning count
        profile = user.userprofile
        profile.warning_count += 1
        if profile.warning_count >= 3:
            profile.trust_score = max(0, profile.trust_score - 10)
        profile.save()
        
        return warning

class DisputeStatus(models.TextChoices):
    OPEN = 'open', 'Open'
    INVESTIGATING = 'investigating', 'Investigating'
    RESOLVED = 'resolved', 'Resolved'
    CLOSED = 'closed', 'Closed'

class Dispute(models.Model):
    """Dispute resolution system"""
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE)
    initiated_by = models.ForeignKey(User, on_delete=models.CASCADE)
    reason = models.CharField(max_length=100)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=DisputeStatus.choices, default=DisputeStatus.OPEN)
    resolution = models.TextField(blank=True)
    resolved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='resolved_disputes')
    created_at = models.DateTimeField(auto_now_add=True)
    resolved_at = models.DateTimeField(null=True, blank=True)