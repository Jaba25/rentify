from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Avg
from django.core.paginator import Paginator
from django.http import JsonResponse
from django.urls import reverse_lazy
from django.views.decorators.csrf import csrf_exempt
from .models import Listing, Category, ListingImage, Review
from .forms import ListingForm, ReviewForm


class BrowseListingsView(ListView):
    model = Listing
    template_name = 'listings/browse.html'
    context_object_name = 'listings'
    paginate_by = 12
    
    def get_queryset(self):
        queryset = Listing.objects.filter(status='active').select_related(
            'owner', 'category'
        ).prefetch_related('images')
        
        # Search functionality
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) | 
                Q(description__icontains=search) |
                Q(category__name__icontains=search)
            )
        
        # Category filter
        category = self.request.GET.get('category')
        if category:
            queryset = queryset.filter(category__slug=category)
        
        # Location filter
        location = self.request.GET.get('location')
        if location:
            queryset = queryset.filter(city__icontains=location)
        
        # Price filter
        min_price = self.request.GET.get('min_price')
        max_price = self.request.GET.get('max_price')
        if min_price:
            queryset = queryset.filter(price_per_day__gte=min_price)
        if max_price:
            queryset = queryset.filter(price_per_day__lte=max_price)
        
        # Delivery filter
        delivery = self.request.GET.get('delivery')
        if delivery:
            queryset = queryset.filter(delivery_option__in=['delivery', 'both'])
        
        # Sorting
        sort_by = self.request.GET.get('sort', 'newest')
        if sort_by == 'price_low':
            queryset = queryset.order_by('price_per_day')
        elif sort_by == 'price_high':
            queryset = queryset.order_by('-price_per_day')
        elif sort_by == 'popular':
            queryset = queryset.order_by('-views', '-created_at')
        else:  # newest
            queryset = queryset.order_by('-created_at')
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Get all categories for dropdown (backwards compatibility)
        context['categories'] = Category.objects.filter(is_active=True)
        
        # Get parent categories for hierarchical browsing
        context['parent_categories'] = Category.objects.filter(
            parent__isnull=True, 
            is_active=True
        ).order_by('order', 'name')
        
        # Get current selected parent for child category display
        selected_category_slug = self.request.GET.get('category', '')
        context['selected_parent'] = None
        context['child_categories'] = []
        
        if selected_category_slug:
            try:
                selected_category = Category.objects.get(slug=selected_category_slug)
                if selected_category.parent:
                    # If selected category is a child, show its parent and siblings
                    context['selected_parent'] = selected_category.parent
                    context['child_categories'] = selected_category.parent.children.filter(is_active=True)
                elif selected_category.is_parent:
                    # If selected category is a parent, show its children
                    context['selected_parent'] = selected_category
                    context['child_categories'] = selected_category.children.filter(is_active=True)
            except Category.DoesNotExist:
                pass
        
        context['current_filters'] = {
            'search': self.request.GET.get('search', ''),
            'category': self.request.GET.get('category', ''),
            'location': self.request.GET.get('location', ''),
            'min_price': self.request.GET.get('min_price', ''),
            'max_price': self.request.GET.get('max_price', ''),
            'delivery': self.request.GET.get('delivery', ''),
            'sort': self.request.GET.get('sort', 'newest'),
        }
        return context


class ListingDetailView(DetailView):
    model = Listing
    template_name = 'listings/detail.html'
    context_object_name = 'listing'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    
    def get_object(self):
        obj = super().get_object()
        # Increment view count
        obj.views += 1
        obj.save(update_fields=['views'])
        return obj
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Get reviews
        context['reviews'] = self.object.reviews.filter(
            is_approved=True
        ).select_related('reviewer')[:5]
        
        # Review form for authenticated users
        if self.request.user.is_authenticated:
            context['review_form'] = ReviewForm()
        
        # Other listings by the same owner
        context['other_listings'] = Listing.objects.filter(
            owner=self.object.owner,
            status='active'
        ).exclude(id=self.object.id)[:4]
        
        # Similar listings
        context['similar_listings'] = Listing.objects.filter(
            category=self.object.category,
            status='active'
        ).exclude(id=self.object.id)[:4]
        
        return context


class CreateListingView(LoginRequiredMixin, CreateView):
    model = Listing
    form_class = ListingForm
    template_name = 'listings/create.html'
    
    def form_valid(self, form):
        form.instance.owner = self.request.user
        response = super().form_valid(form)
        
        # Handle image uploads
        images = self.request.FILES.getlist('images')
        for i, image in enumerate(images):
            ListingImage.objects.create(
                listing=self.object,
                image=image,
                is_primary=(i == 0),
                order=i
            )
        
        messages.success(
            self.request, 
            'Your listing has been created successfully!'
        )
        return response


class UpdateListingView(LoginRequiredMixin, UpdateView):
    model = Listing
    form_class = ListingForm
    template_name = 'listings/edit.html'
    
    def get_queryset(self):
        return Listing.objects.filter(owner=self.request.user)
    
    def form_valid(self, form):
        response = super().form_valid(form)
        
        # Handle new image uploads
        images = self.request.FILES.getlist('images')
        for i, image in enumerate(images):
            existing_count = self.object.images.count()
            ListingImage.objects.create(
                listing=self.object,
                image=image,
                order=existing_count + i
            )
        
        messages.success(
            self.request, 
            'Your listing has been updated successfully!'
        )
        return response


class DeleteListingView(LoginRequiredMixin, DeleteView):
    model = Listing
    template_name = 'listings/delete.html'
    success_url = reverse_lazy('users:my_listings')
    
    def get_queryset(self):
        return Listing.objects.filter(owner=self.request.user)


class CategoryListView(ListView):
    model = Listing
    template_name = 'listings/category.html'
    context_object_name = 'listings'
    paginate_by = 12
    
    def get_queryset(self):
        self.category = get_object_or_404(Category, slug=self.kwargs['slug'])
        
        # Get all categories (current + all children)
        categories = [self.category] + self.category.get_all_children()
        
        queryset = Listing.objects.filter(
            category__in=categories,
            status='active'
        ).select_related('owner', 'category').prefetch_related('images')
        
        # Apply filters
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) | 
                Q(description__icontains=search)
            )
        
        location = self.request.GET.get('location')
        if location:
            queryset = queryset.filter(city__icontains=location)
        
        min_price = self.request.GET.get('min_price')
        if min_price:
            queryset = queryset.filter(price_per_day__gte=min_price)
            
        max_price = self.request.GET.get('max_price')
        if max_price:
            queryset = queryset.filter(price_per_day__lte=max_price)
        
        # Sorting
        sort_by = self.request.GET.get('sort', 'newest')
        if sort_by == 'price_low':
            queryset = queryset.order_by('price_per_day')
        elif sort_by == 'price_high':
            queryset = queryset.order_by('-price_per_day')
        elif sort_by == 'popular':
            queryset = queryset.order_by('-views', '-created_at')
        else:  # newest
            queryset = queryset.order_by('-created_at')
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['category'] = self.category
        
        # Get subcategories if this is a parent category
        context['subcategories'] = self.category.children.filter(is_active=True).order_by('order', 'name')
        
        return context


class AddReviewView(LoginRequiredMixin, CreateView):
    model = Review
    form_class = ReviewForm
    
    def form_valid(self, form):
        listing = get_object_or_404(Listing, slug=self.kwargs['slug'])
        
        # Check if user has already reviewed this listing
        if Review.objects.filter(listing=listing, reviewer=self.request.user).exists():
            messages.error(self.request, 'You have already reviewed this listing.')
            return redirect(listing.get_absolute_url())
        
        form.instance.listing = listing
        form.instance.reviewer = self.request.user
        
        response = super().form_valid(form)
        
        messages.success(self.request, 'Your review has been added successfully!')
        return redirect(listing.get_absolute_url())


def search_suggestions(request):
    """AJAX endpoint for search suggestions"""
    query = request.GET.get('q', '')
    if len(query) < 2:
        return JsonResponse({'suggestions': []})
    
    # Get listing suggestions
    listings = Listing.objects.filter(
        Q(title__icontains=query) | Q(description__icontains=query),
        status='active'
    )[:5]
    
    # Get category suggestions
    categories = Category.objects.filter(name__icontains=query)[:3]
    
    suggestions = []
    
    # Add listing suggestions
    for listing in listings:
        suggestions.append({
            'type': 'listing',
            'title': listing.title,
            'url': listing.get_absolute_url(),
            'price': str(listing.price_per_day),
            'location': listing.city
        })
    
    # Add category suggestions
    for category in categories:
        suggestions.append({
            'type': 'category',
            'title': category.name,
            'url': category.get_absolute_url()
        })
    
    return JsonResponse({'suggestions': suggestions})


@login_required
def delete_image(request, image_id):
    """AJAX endpoint to delete a listing image"""
    if request.method != 'POST':
        return JsonResponse({'success': False, 'error': 'Invalid method'})
    
    try:
        image = get_object_or_404(ListingImage, id=image_id)
        listing = image.listing
        
        # Check if user owns the listing
        if listing.owner != request.user:
            return JsonResponse({'success': False, 'error': 'Permission denied'})
        
        # Don't allow deletion if it's the only image
        if listing.images.count() <= 1:
            return JsonResponse({'success': False, 'error': 'Cannot delete the only image'})
        
        # If this was the primary image, set another one as primary
        was_primary = image.is_primary
        image.delete()
        
        if was_primary:
            # Set the first remaining image as primary
            first_image = listing.images.first()
            if first_image:
                first_image.is_primary = True
                first_image.save()
        
        return JsonResponse({'success': True})
        
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)})


@login_required
def set_primary_image(request, image_id):
    """AJAX endpoint to set an image as primary"""
    if request.method != 'POST':
        return JsonResponse({'success': False, 'error': 'Invalid method'})
    
    try:
        image = get_object_or_404(ListingImage, id=image_id)
        listing = image.listing
        
        # Check if user owns the listing
        if listing.owner != request.user:
            return JsonResponse({'success': False, 'error': 'Permission denied'})
        
        # Remove primary status from all images of this listing
        listing.images.update(is_primary=False)
        
        # Set this image as primary
        image.is_primary = True
        image.save()
        
        return JsonResponse({'success': True})
        
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}) 