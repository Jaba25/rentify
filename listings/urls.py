from django.urls import path
from . import views

app_name = 'listings'

urlpatterns = [
    path('', views.BrowseListingsView.as_view(), name='browse'),
    path('create/', views.CreateListingView.as_view(), name='create'),
    path('category/<slug:slug>/', views.CategoryListView.as_view(), name='category'),
    path('<slug:slug>/', views.ListingDetailView.as_view(), name='detail'),
    path('<slug:slug>/edit/', views.UpdateListingView.as_view(), name='edit'),
    path('<slug:slug>/delete/', views.DeleteListingView.as_view(), name='delete'),
    path('<slug:slug>/review/', views.AddReviewView.as_view(), name='add_review'),
    
    # AJAX endpoints
    path('api/search-suggestions/', views.search_suggestions, name='search_suggestions'),
    path('api/delete-image/<int:image_id>/', views.delete_image, name='delete_image'),
    path('api/set-primary-image/<int:image_id>/', views.set_primary_image, name='set_primary_image'),
] 