from django.shortcuts import render, redirect
from django.views.generic import TemplateView, FormView
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from listings.models import Listing, Category
from .models import FAQ, ContactMessage
from .forms import ContactForm


class HomeView(TemplateView):
    template_name = 'core/home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Get featured listings
        context['featured_listings'] = Listing.objects.filter(
            is_featured=True, 
            status='active'
        ).select_related('owner', 'category').prefetch_related('images')[:6]
        
        # Get popular categories
        context['categories'] = Category.objects.all()[:8]
        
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
                subject=f"Rentify Georgia Contact: {contact_message.subject}",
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