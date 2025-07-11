from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('how-it-works/', views.HowItWorksView.as_view(), name='how_it_works'),
    path('trust-safety/', views.TrustSafetyView.as_view(), name='trust_safety'),
    path('help/', views.HelpView.as_view(), name='help'),
    path('contact/', views.ContactView.as_view(), name='contact'),
    
    # Static pages
    path('about/', views.AboutView.as_view(), name='about'),
    path('careers/', views.CareersView.as_view(), name='careers'),
    path('press/', views.PressView.as_view(), name='press'),
    path('terms/', views.TermsView.as_view(), name='terms'),
    path('privacy/', views.PrivacyView.as_view(), name='privacy'),
    path('refund-policy/', views.RefundPolicyView.as_view(), name='refund_policy'),
] 