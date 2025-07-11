from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone
from decimal import Decimal


class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending Approval'),
        ('confirmed', 'Confirmed'),
        ('active', 'Active Rental'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
        ('disputed', 'Disputed'),
    ]

    PAYMENT_STATUS_CHOICES = [
        ('pending', 'Payment Pending'),
        ('paid', 'Paid'),
        ('refunded', 'Refunded'),
        ('partial_refund', 'Partially Refunded'),
    ]

    # Booking details
    listing = models.ForeignKey('listings.Listing', on_delete=models.CASCADE, related_name='bookings')
    renter = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    
    # Dates
    start_date = models.DateField()
    end_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Pricing
    daily_rate = models.DecimalField(max_digits=10, decimal_places=2)
    total_days = models.PositiveIntegerField()
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    delivery_fee = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    security_deposit = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    service_fee = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Status and payment
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS_CHOICES, default='pending')
    
    # Additional information
    special_instructions = models.TextField(blank=True)
    pickup_address = models.TextField(blank=True)
    delivery_address = models.TextField(blank=True)
    
    # Tracking
    pickup_confirmed_at = models.DateTimeField(blank=True, null=True)
    return_confirmed_at = models.DateTimeField(blank=True, null=True)
    
    # Payment information (placeholders for Stripe integration)
    payment_intent_id = models.CharField(max_length=255, blank=True, null=True)
    stripe_charge_id = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Booking #{self.id} - {self.listing.title} by {self.renter.username}"

    def get_absolute_url(self):
        return reverse('bookings:detail', kwargs={'pk': self.pk})

    def calculate_total(self):
        """Calculate the total booking amount"""
        from datetime import timedelta
        
        days = (self.end_date - self.start_date).days + 1
        self.total_days = days
        self.subtotal = self.daily_rate * days
        
        # Calculate service fee (5% of subtotal)
        self.service_fee = self.subtotal * Decimal('0.05')
        
        # Calculate total
        self.total_amount = self.subtotal + self.delivery_fee + self.security_deposit + self.service_fee
        
        return self.total_amount

    def duration_days(self):
        """Return the duration of the booking in days"""
        return (self.end_date - self.start_date).days + 1

    def can_cancel(self):
        """Check if booking can be cancelled"""
        return self.status in ['pending', 'confirmed'] and self.start_date > timezone.now().date()

    def can_review(self):
        """Check if the booking can be reviewed"""
        return self.status == 'completed' and not hasattr(self, 'review')

    def is_active(self):
        """Check if the booking is currently active"""
        today = timezone.now().date()
        return self.status == 'active' and self.start_date <= today <= self.end_date


class BookingMessage(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"Message from {self.sender.username} for Booking #{self.booking.id}" 