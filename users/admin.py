from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import UserProfile, Verification


class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False
    verbose_name_plural = 'Profile'
    fields = ('phone_number', 'date_of_birth', 'city', 'address', 'profile_picture', 'is_verified')


class UserAdmin(BaseUserAdmin):
    inlines = (UserProfileInline,)
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_active', 'date_joined', 'get_is_verified')
    list_filter = ('is_active', 'is_staff', 'date_joined', 'userprofile__is_verified')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    
    def get_is_verified(self, obj):
        try:
            return obj.userprofile.is_verified
        except UserProfile.DoesNotExist:
            return False
    get_is_verified.boolean = True
    get_is_verified.short_description = 'Verified'


@admin.register(Verification)
class VerificationAdmin(admin.ModelAdmin):
    list_display = ('user', 'verification_type', 'status', 'submitted_at', 'reviewed_at')
    list_filter = ('verification_type', 'status', 'submitted_at')
    search_fields = ('user__username', 'user__email')
    readonly_fields = ('submitted_at',)
    fields = (
        'user', 'verification_type', 'status', 'document_image',
        'phone_verified', 'email_verified', 'verification_code',
        'submitted_at', 'reviewed_at', 'notes'
    )
    
    actions = ['approve_verification', 'reject_verification']
    
    def approve_verification(self, request, queryset):
        count = 0
        for verification in queryset:
            verification.status = 'approved'
            verification.save()
            
            # Update user profile verification status
            if verification.verification_type == 'id_document':
                verification.user.userprofile.is_verified = True
                verification.user.userprofile.save()
            
            count += 1
        
        self.message_user(request, f'{count} verifications approved successfully.')
    approve_verification.short_description = 'Approve selected verifications'
    
    def reject_verification(self, request, queryset):
        count = queryset.update(status='rejected')
        self.message_user(request, f'{count} verifications rejected.')
    reject_verification.short_description = 'Reject selected verifications'


# Re-register UserAdmin
admin.site.unregister(User)
admin.site.register(User, UserAdmin) 