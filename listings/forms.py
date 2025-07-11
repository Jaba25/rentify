from django import forms
from .models import Listing, Review, Category


class ListingForm(forms.ModelForm):
    images = forms.ImageField(
        required=False,
        help_text='Select an image for your listing',
        widget=forms.ClearableFileInput(attrs={'class': 'form-control'})
    )
    
    class Meta:
        model = Listing
        fields = [
            'title', 'description', 'category', 'condition', 'brand', 'model', 'year',
            'price_per_day', 'price_per_week', 'security_deposit',
            'city', 'address', 'delivery_option', 'delivery_fee',
            'min_rental_days', 'max_rental_days', 'rules', 'damage_policy'
        ]
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Professional DSLR Camera Canon EOS R5'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Describe your item in detail...'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'condition': forms.Select(attrs={'class': 'form-select'}),
            'brand': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Canon'}),
            'model': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., EOS R5'}),
            'year': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '2023'}),
            'price_per_day': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0.01', 'placeholder': '10.00'}),
            'price_per_week': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0', 'placeholder': '60.00'}),
            'security_deposit': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0', 'placeholder': '0.00'}),
            'city': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Tbilisi'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Approximate address or district'}),
            'delivery_option': forms.Select(attrs={'class': 'form-select'}),
            'delivery_fee': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0', 'placeholder': '0.00'}),
            'min_rental_days': forms.NumberInput(attrs={'class': 'form-control', 'min': '1', 'max': '365', 'placeholder': '1'}),
            'max_rental_days': forms.NumberInput(attrs={'class': 'form-control', 'min': '1', 'max': '365', 'placeholder': '30'}),
            'rules': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'e.g., No outdoor use in rain, Must be returned clean, etc.'}),
            'damage_policy': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Describe your damage policy and what renters are responsible for...'}),
        }


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'comment']
        widgets = {
            'rating': forms.RadioSelect(choices=[(i, i) for i in range(1, 6)]),
            'comment': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4, 
                'placeholder': 'Share your experience with this rental...'
            }),
        }


class ListingSearchForm(forms.Form):
    search = forms.CharField(
        max_length=255,
        required=False,
        widget=forms.TextInput(attrs={
            'placeholder': 'Search for items...',
            'class': 'form-control'
        })
    )
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        required=False,
        empty_label="All Categories",
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    location = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={
            'placeholder': 'City or location',
            'class': 'form-control'
        })
    )
    min_price = forms.DecimalField(
        max_digits=8,
        decimal_places=2,
        required=False,
        widget=forms.NumberInput(attrs={
            'placeholder': 'Min price',
            'class': 'form-control'
        })
    )
    max_price = forms.DecimalField(
        max_digits=8,
        decimal_places=2,
        required=False,
        widget=forms.NumberInput(attrs={
            'placeholder': 'Max price',
            'class': 'form-control'
        })
    )
    delivery = forms.BooleanField(
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )
    
    SORT_CHOICES = [
        ('newest', 'Newest First'),
        ('price_low', 'Price: Low to High'),
        ('price_high', 'Price: High to Low'),
        ('popular', 'Most Popular'),
    ]
    
    sort = forms.ChoiceField(
        choices=SORT_CHOICES,
        required=False,
        initial='newest',
        widget=forms.Select(attrs={'class': 'form-select'})
    ) 