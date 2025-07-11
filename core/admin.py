from django.contrib import admin
from .models import FAQ, ContactMessage


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('question', 'is_active', 'order', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('question', 'answer')
    list_editable = ('is_active', 'order')
    
    fieldsets = (
        ('FAQ Content', {
            'fields': ('question', 'answer')
        }),
        ('Settings', {
            'fields': ('is_active', 'order')
        }),
    )


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('subject', 'name', 'email', 'category', 'is_resolved', 'created_at')
    list_filter = ('category', 'is_resolved', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('created_at',)
    
    fieldsets = (
        ('Contact Information', {
            'fields': ('name', 'email', 'category')
        }),
        ('Message', {
            'fields': ('subject', 'message')
        }),
        ('Status', {
            'fields': ('is_resolved', 'resolved_at')
        }),
        ('Timestamps', {
            'fields': ('created_at',)
        }),
    )
    
    actions = ['mark_as_resolved', 'mark_as_unresolved']
    
    def mark_as_resolved(self, request, queryset):
        from django.utils import timezone
        count = queryset.update(is_resolved=True, resolved_at=timezone.now())
        self.message_user(request, f'{count} messages marked as resolved.')
    mark_as_resolved.short_description = 'Mark selected messages as resolved'
    
    def mark_as_unresolved(self, request, queryset):
        count = queryset.update(is_resolved=False, resolved_at=None)
        self.message_user(request, f'{count} messages marked as unresolved.')
    mark_as_unresolved.short_description = 'Mark selected messages as unresolved' 