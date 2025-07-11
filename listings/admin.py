from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Listing, ListingImage, Review


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'icon', 'listing_count', 'created_at')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('created_at',)
    
    def listing_count(self, obj):
        return obj.listings.count()
    listing_count.short_description = 'Listings'


class ListingImageInline(admin.TabularInline):
    model = ListingImage
    extra = 1
    fields = ('image', 'caption', 'is_primary', 'order')


@admin.register(Listing)
class ListingAdmin(admin.ModelAdmin):
    list_display = (
        'title', 'owner', 'category', 'price_per_day', 'city', 
        'status', 'is_featured', 'views', 'created_at'
    )
    list_filter = ('status', 'category', 'is_featured', 'condition', 'delivery_option', 'created_at')
    search_fields = ('title', 'description', 'owner__username', 'city')
    readonly_fields = ('slug', 'views', 'created_at', 'updated_at')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ListingImageInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'description', 'category', 'owner')
        }),
        ('Item Details', {
            'fields': ('condition', 'brand', 'model', 'year')
        }),
        ('Pricing', {
            'fields': ('price_per_day', 'price_per_week', 'security_deposit')
        }),
        ('Location & Delivery', {
            'fields': ('city', 'address', 'latitude', 'longitude', 'delivery_option', 'delivery_fee')
        }),
        ('Rental Terms', {
            'fields': ('min_rental_days', 'max_rental_days', 'rules', 'damage_policy')
        }),
        ('Status & Metadata', {
            'fields': ('status', 'is_featured', 'views', 'created_at', 'updated_at')
        }),
    )
    
    actions = ['mark_as_featured', 'mark_as_not_featured', 'mark_as_active', 'mark_as_inactive']
    
    def mark_as_featured(self, request, queryset):
        count = queryset.update(is_featured=True)
        self.message_user(request, f'{count} listings marked as featured.')
    mark_as_featured.short_description = 'Mark selected listings as featured'
    
    def mark_as_not_featured(self, request, queryset):
        count = queryset.update(is_featured=False)
        self.message_user(request, f'{count} listings removed from featured.')
    mark_as_not_featured.short_description = 'Remove from featured'
    
    def mark_as_active(self, request, queryset):
        count = queryset.update(status='active')
        self.message_user(request, f'{count} listings marked as active.')
    mark_as_active.short_description = 'Mark as active'
    
    def mark_as_inactive(self, request, queryset):
        count = queryset.update(status='inactive')
        self.message_user(request, f'{count} listings marked as inactive.')
    mark_as_inactive.short_description = 'Mark as inactive'


@admin.register(ListingImage)
class ListingImageAdmin(admin.ModelAdmin):
    list_display = ('listing', 'caption', 'is_primary', 'order', 'uploaded_at')
    list_filter = ('is_primary', 'uploaded_at')
    search_fields = ('listing__title', 'caption')
    list_editable = ('is_primary', 'order')


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('listing', 'reviewer', 'rating', 'is_approved', 'created_at')
    list_filter = ('rating', 'is_approved', 'created_at')
    search_fields = ('listing__title', 'reviewer__username', 'comment')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Review Information', {
            'fields': ('listing', 'reviewer', 'rating', 'comment')
        }),
        ('Moderation', {
            'fields': ('is_approved',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )
    
    actions = ['approve_reviews', 'disapprove_reviews']
    
    def approve_reviews(self, request, queryset):
        count = queryset.update(is_approved=True)
        self.message_user(request, f'{count} reviews approved.')
    approve_reviews.short_description = 'Approve selected reviews'
    
    def disapprove_reviews(self, request, queryset):
        count = queryset.update(is_approved=False)
        self.message_user(request, f'{count} reviews disapproved.')
    disapprove_reviews.short_description = 'Disapprove selected reviews' 