from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import TemplateView, FormView
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from listings.models import Listing, Category
from .models import FAQ, ContactMessage
from .forms import ContactForm, ContactOwnerForm
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import ListView
from .models import Notification
from django.contrib.auth.mixins import LoginRequiredMixin


class HomeView(TemplateView):
    template_name = 'core/home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Get featured listings
        context['featured_listings'] = Listing.objects.filter(
            is_featured=True, 
            status='active'
        ).select_related('owner', 'category').prefetch_related('images')[:6]
        
        # Get popular categories (parent categories only)
        context['categories'] = Category.objects.filter(parent__isnull=True, is_active=True).order_by('order')[:8]
        
        # Platform statistics (mock data for now)
        context['stats'] = {
            'total_items': Listing.objects.filter(status='active').count() or 1250,
            'happy_users': 3500,
            'cities': 12,
            'avg_rating': 4.8
        }
        
        return context


class HowItWorksView(TemplateView):
    template_name = 'core/how_it_works.html'


class TrustSafetyView(TemplateView):
    template_name = 'core/trust_safety.html'


class HelpView(TemplateView):
    template_name = 'core/help.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['faqs'] = FAQ.objects.filter(is_active=True)
        return context


class ContactView(FormView):
    template_name = 'core/contact.html'
    form_class = ContactForm
    success_url = '/contact/'
    
    def form_valid(self, form):
        # Save contact message
        contact_message = ContactMessage.objects.create(
            name=form.cleaned_data['name'],
            email=form.cleaned_data['email'],
            category=form.cleaned_data['category'],
            subject=form.cleaned_data['subject'],
            message=form.cleaned_data['message']
        )
        
        # Send email notification (optional)
        try:
            send_mail(
                subject=f"Kiro Contact: {contact_message.subject}",
                message=contact_message.message,
                from_email=contact_message.email,
                recipient_list=[settings.DEFAULT_FROM_EMAIL],
                fail_silently=True,
            )
        except:
            pass
        
        messages.success(
            self.request, 
            "Thank you for your message! We'll get back to you within 24 hours."
        )
        return super().form_valid(form)


# Static page views
class AboutView(TemplateView):
    template_name = 'core/about.html'


class CareersView(TemplateView):
    template_name = 'core/careers.html'


class PressView(TemplateView):
    template_name = 'core/press.html'


class TermsView(TemplateView):
    template_name = 'core/terms.html'


class PrivacyView(TemplateView):
    template_name = 'core/privacy.html'


class RefundPolicyView(TemplateView):
    template_name = 'core/refund_policy.html' 


class ContactOwnerView(LoginRequiredMixin, FormView):
    """View for users to contact listing owners"""
    template_name = 'core/contact_owner.html'
    form_class = ContactOwnerForm
    
    def get_listing(self):
        return get_object_or_404(Listing, slug=self.kwargs['slug'])
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['listing'] = self.get_listing()
        return context
    
    def form_valid(self, form):
        try:
            listing = self.get_listing()
            message = form.cleaned_data['message']
            
            # Prevent users from messaging themselves
            if self.request.user == listing.owner:
                messages.error(self.request, 'You cannot send a message to yourself.')
                return redirect('listings:detail', slug=listing.slug)
            
            # Create notification for the owner
            Notification.objects.create(
                recipient=listing.owner,
                notification_type='message_received',
                title='New Message About Your Listing',
                message=f'{self.request.user.first_name or self.request.user.username} sent you a message about "{listing.title}": {message}',
                listing=listing,
                action_url=listing.get_absolute_url()
            )
            
            messages.success(self.request, 'Your message has been sent to the owner!')
            return redirect('listings:detail', slug=listing.slug)
            
        except Exception as e:
            messages.error(self.request, 'Error while sending message. Please try again.')
            return self.form_invalid(form)
    
    def form_invalid(self, form):
        messages.error(self.request, 'Please check your message and try again.')
        return super().form_invalid(form)


@login_required
def mark_notification_read(request, notification_id):
    """Mark a specific notification as read"""
    if request.method == 'POST':
        try:
            notification = Notification.objects.get(
                id=notification_id,
                recipient=request.user
            )
            notification.mark_as_read()
            return JsonResponse({'success': True})
        except Notification.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Notification not found'})
    return JsonResponse({'success': False, 'error': 'Invalid request method'})


@login_required
def mark_all_notifications_read(request):
    """Mark all notifications as read for the current user"""
    if request.method == 'POST':
        Notification.objects.filter(
            recipient=request.user,
            is_read=False
        ).update(is_read=True)
        return JsonResponse({'success': True})
    return JsonResponse({'success': False, 'error': 'Invalid request method'})


@login_required
def get_unread_count(request):
    """Get the count of unread notifications for the current user"""
    count = Notification.objects.filter(
        recipient=request.user,
        is_read=False
    ).count()
    return JsonResponse({'count': count})


class NotificationListView(ListView):
    model = Notification
    template_name = 'users/notifications.html'
    context_object_name = 'notifications'
    paginate_by = 20
    
    def get_queryset(self):
        return Notification.objects.filter(
            recipient=self.request.user
        ).order_by('-created_at') 