from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Field, Submit, Row, Column, Fieldset
from .models import Booking, BookingMessage


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = [
            'start_date', 'end_date', 'phone_number', 'rental_reason',
            'special_instructions', 'pickup_address', 'delivery_address'
        ]
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
            'phone_number': forms.TextInput(attrs={'type': 'tel'}),
            'rental_reason': forms.Textarea(attrs={'rows': 3}),
            'special_instructions': forms.Textarea(attrs={'rows': 3}),
            'pickup_address': forms.Textarea(attrs={'rows': 2}),
            'delivery_address': forms.Textarea(attrs={'rows': 2}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Fieldset(
                'Rental Dates',
                Row(
                    Column('start_date', css_class='form-group col-md-6 mb-3'),
                    Column('end_date', css_class='form-group col-md-6 mb-3'),
                ),
            ),
            Fieldset(
                'Pickup & Delivery',
                Field('pickup_address', css_class='form-group mb-3'),
                Field('delivery_address', css_class='form-group mb-3'),
            ),
            Field('special_instructions', css_class='form-group mb-3'),
            Submit('submit', 'Send Booking Request', css_class='btn btn-primary')
        )
        
        # Add form control classes
        for field in self.fields:
            self.fields[field].widget.attrs['class'] = 'form-control'
        
        # Add placeholders
        self.fields['special_instructions'].widget.attrs['placeholder'] = 'Any special instructions or questions for the owner...'
        self.fields['pickup_address'].widget.attrs['placeholder'] = 'Where would you like to pick up the item?'
        self.fields['delivery_address'].widget.attrs['placeholder'] = 'Delivery address (if applicable)'

    def clean(self):
        cleaned_data = super().clean()
        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')
        
        if start_date and end_date:
            if start_date >= end_date:
                raise forms.ValidationError('End date must be after start date.')
            
            # Check if dates are in the future
            from django.utils import timezone
            today = timezone.now().date()
            if start_date < today:
                raise forms.ValidationError('Start date must be in the future.')
        
        return cleaned_data


class BookingMessageForm(forms.ModelForm):
    class Meta:
        model = BookingMessage
        fields = ['message']
        widgets = {
            'message': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Type your message here...',
                'class': 'form-control'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Field('message', css_class='form-group mb-3'),
            Submit('submit', 'Send Message', css_class='btn btn-primary')
        )


class BookingStatusForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['status']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-select'})
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Field('status', css_class='form-group mb-3'),
            Submit('submit', 'Update Status', css_class='btn btn-warning')
        ) 