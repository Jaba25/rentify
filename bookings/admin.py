from django.contrib import admin
from django.utils.html import format_html
from .models import Booking, BookingMessage


class BookingMessageInline(admin.TabularInline):
    model = BookingMessage
    extra = 0
    readonly_fields = ('sender', 'created_at', 'is_read')
    fields = ('sender', 'message', 'created_at', 'is_read')


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'listing', 'renter', 'start_date', 'end_date', 
        'total_amount', 'status', 'payment_status', 'created_at'
    )
    list_filter = ('status', 'payment_status', 'created_at', 'start_date')
    search_fields = (
        'listing__title', 'renter__username', 'renter__email',
        'listing__owner__username'
    )
    readonly_fields = (
        'created_at', 'updated_at', 'total_days', 'subtotal', 
        'service_fee', 'total_amount'
    )
    inlines = [BookingMessageInline]
    
    fieldsets = (
        ('Booking Information', {
            'fields': ('listing', 'renter', 'start_date', 'end_date')
        }),
        ('Pricing', {
            'fields': (
                'daily_rate', 'total_days', 'subtotal', 'delivery_fee',
                'security_deposit', 'service_fee', 'total_amount'
            )
        }),
        ('Status', {
            'fields': ('status', 'payment_status')
        }),
        ('Addresses', {
            'fields': ('pickup_address', 'delivery_address', 'special_instructions')
        }),
        ('Tracking', {
            'fields': ('pickup_confirmed_at', 'return_confirmed_at')
        }),
        ('Payment Info', {
            'fields': ('payment_intent_id', 'stripe_charge_id')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )
    
    actions = ['confirm_bookings', 'cancel_bookings', 'mark_as_completed']
    
    def confirm_bookings(self, request, queryset):
        count = queryset.filter(status='pending').update(status='confirmed')
        self.message_user(request, f'{count} bookings confirmed.')
    confirm_bookings.short_description = 'Confirm selected pending bookings'
    
    def cancel_bookings(self, request, queryset):
        count = queryset.exclude(status__in=['completed', 'cancelled']).update(status='cancelled')
        self.message_user(request, f'{count} bookings cancelled.')
    cancel_bookings.short_description = 'Cancel selected bookings'
    
    def mark_as_completed(self, request, queryset):
        count = queryset.filter(status='active').update(status='completed')
        self.message_user(request, f'{count} bookings marked as completed.')
    mark_as_completed.short_description = 'Mark as completed'


@admin.register(BookingMessage)
class BookingMessageAdmin(admin.ModelAdmin):
    list_display = ('booking', 'sender', 'message_preview', 'created_at', 'is_read')
    list_filter = ('is_read', 'created_at')
    search_fields = ('booking__id', 'sender__username', 'message')
    readonly_fields = ('created_at',)
    
    def message_preview(self, obj):
        return obj.message[:50] + '...' if len(obj.message) > 50 else obj.message
    message_preview.short_description = 'Message' 