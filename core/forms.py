from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Field, Submit
from .models import FAQ, ContactMessage


class ContactForm(forms.ModelForm):
    CATEGORY_CHOICES = [
        ('general', 'General Inquiry'),
        ('support', 'Technical Support'),
        ('billing', 'Billing Question'),
        ('partnership', 'Partnership Inquiry'),
        ('feedback', 'Feedback'),
        ('other', 'Other'),
    ]
    
    category = forms.ChoiceField(choices=CATEGORY_CHOICES, widget=forms.Select(attrs={'class': 'form-select'}))
    
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'category', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'subject': forms.TextInput(attrs={'class': 'form-control'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 6}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Field('name'),
            Field('email'),
            Field('category'),
            Field('subject'),
            Field('message'),
            Submit('submit', 'Send Message', css_class='btn btn-primary')
        )


class ContactOwnerForm(forms.Form):
    message = forms.CharField(
        widget=forms.Textarea(attrs={
            'rows': 6,
            'class': 'form-control',
            'placeholder': 'Hi! I\'m interested in renting your item. Could you please provide more details about...'
        }),
        label='Your Message',
        required=True
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Field('message'),
            Submit('submit', 'Send Message', css_class='btn btn-primary')
        ) 