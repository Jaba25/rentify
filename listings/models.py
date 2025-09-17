from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils.text import slugify
from django.utils import timezone



class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='children')
    icon = models.CharField(max_length=50, help_text="Bootstrap icon class")
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0, help_text="Order of display")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['order', 'name']

    def __str__(self):
        if self.parent:
            return f"{self.parent.name} > {self.name}"
        return self.name

    def get_absolute_url(self):
        return reverse('listings:category', kwargs={'slug': self.slug})

    @property
    def is_parent(self):
        """Check if this category has children"""
        return self.children.exists()

    def get_all_children(self):
        """Get all child categories recursively"""
        children = []
        for child in self.children.filter(is_active=True):
            children.append(child)
            children.extend(child.get_all_children())
        return children

    def get_ancestors(self):
        """Get all parent categories up to root"""
        ancestors = []
        current = self.parent
        while current:
            ancestors.insert(0, current)
            current = current.parent
        return ancestors

    def get_listings_count(self):
        """Get count of active listings in this category and all subcategories"""
        from django.db.models import Q
        categories = [self] + self.get_all_children()
        return Listing.objects.filter(
            category__in=categories,
            status='active'
        ).count()


class Listing(models.Model):
    CONDITION_CHOICES = [
        ('new', 'Like New'),
        ('excellent', 'Excellent'),
        ('good', 'Good'),
        ('fair', 'Fair'),
    ]

    DELIVERY_CHOICES = [
        ('pickup', 'Pickup Only'),
        ('delivery', 'Delivery Available'),
        ('both', 'Pickup & Delivery'),
    ]

    STATUS_CHOICES = [
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('rented', 'Currently Rented'),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='listings')
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='listings')
    
    # Pricing
    price_per_day = models.DecimalField(max_digits=10, decimal_places=2)
    price_per_week = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    security_deposit = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    # Item details
    condition = models.CharField(max_length=20, choices=CONDITION_CHOICES)
    brand = models.CharField(max_length=100, blank=True)
    model = models.CharField(max_length=100, blank=True)
    year = models.PositiveIntegerField(blank=True, null=True)
    
    # Location
    city = models.CharField(max_length=100)
    address = models.TextField(blank=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    
    # Delivery and availability
    delivery_option = models.CharField(max_length=20, choices=DELIVERY_CHOICES, default='pickup')
    delivery_fee = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    min_rental_days = models.PositiveIntegerField(default=1)
    max_rental_days = models.PositiveIntegerField(default=30)
    
    # Rules and policies
    rules = models.TextField(blank=True, help_text="Rules for using this item")
    damage_policy = models.TextField(blank=True)
    
    # Status and metadata
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    is_featured = models.BooleanField(default=False)
    views = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            # Generate slug from title
            base_slug = slugify(self.title)
            
            # If slugify returns empty (common with non-Latin scripts like Georgian), create a fallback
            if not base_slug:
                # Create a temporary slug, will be updated after save when we have an ID
                base_slug = f"listing-temp-{timezone.now().timestamp()}"
            
            slug = base_slug
            counter = 1
            
            # Ensure unique slug
            while Listing.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            
            self.slug = slug
        
        super().save(*args, **kwargs)
        
        # If we used a temporary slug and now have an ID, update it
        if self.slug.startswith('listing-temp-') and self.pk:
            base_slug = f"listing-{self.pk}"
            slug = base_slug
            counter = 1
            
            while Listing.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            
            self.slug = slug
            # Save again with the proper slug
            super().save(update_fields=['slug'])

    def get_absolute_url(self):
        return reverse('listings:detail', kwargs={'slug': self.slug})

    def average_rating(self):
        reviews = self.reviews.filter(is_approved=True)
        if reviews.exists():
            return round(reviews.aggregate(models.Avg('rating'))['rating__avg'], 1)
        return 0

    def total_reviews(self):
        return self.reviews.filter(is_approved=True).count()

    def is_available(self, start_date, end_date):
        from bookings.models import Booking
        overlapping_bookings = Booking.objects.filter(
            listing=self,
            status__in=['confirmed', 'active'],
            start_date__lte=end_date,
            end_date__gte=start_date
        )
        return not overlapping_bookings.exists()
    
    def get_booked_dates(self):
        """Get all booked dates for this listing"""
        from bookings.models import Booking
        from datetime import timedelta
        
        booked_dates = []
        bookings = Booking.objects.filter(
            listing=self,
            status__in=['confirmed', 'active']
        )
        
        for booking in bookings:
            current_date = booking.start_date
            while current_date <= booking.end_date:
                booked_dates.append(current_date.strftime('%Y-%m-%d'))
                current_date += timedelta(days=1)
        
        return booked_dates
    
    def get_availability_status(self):
        """Get current availability status"""
        from bookings.models import Booking
        from django.utils import timezone
        
        # Check if currently rented
        today = timezone.now().date()
        active_booking = Booking.objects.filter(
            listing=self,
            status='active',
            start_date__lte=today,
            end_date__gte=today
        ).first()
        
        if active_booking:
            return {
                'status': 'rented',
                'message': f'Currently rented until {active_booking.end_date}',
                'available_from': active_booking.end_date
            }
        
        # Check upcoming bookings
        upcoming_booking = Booking.objects.filter(
            listing=self,
            status='confirmed',
            start_date__gt=today
        ).order_by('start_date').first()
        
        if upcoming_booking:
            return {
                'status': 'available',
                'message': f'Available until {upcoming_booking.start_date}',
                'next_booking': upcoming_booking.start_date
            }
        
        return {
            'status': 'available',
            'message': 'Available for booking',
            'next_booking': None
        }
    
    @property
    def reviewers(self):
        """Get all users who have reviewed this listing"""
        return [review.reviewer for review in self.reviews.filter(is_approved=True)]


class ListingImage(models.Model):
    listing = models.ForeignKey(Listing, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='listing_images/')
    caption = models.CharField(max_length=200, blank=True)
    is_primary = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', 'uploaded_at']

    def __str__(self):
        return f"Image for {self.listing.title}"


class Review(models.Model):
    listing = models.ForeignKey(Listing, on_delete=models.CASCADE, related_name='reviews')
    reviewer = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    comment = models.TextField()
    is_approved = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        unique_together = ['listing', 'reviewer']

    def __str__(self):
        return f"Review by {self.reviewer.username} for {self.listing.title}" 