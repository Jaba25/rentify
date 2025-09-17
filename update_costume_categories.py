#!/usr/bin/env python
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rentify_georgia.settings')
django.setup()

from listings.models import Category, Listing
from django.utils.text import slugify

def update_categories():
    print("Starting category update...")
    
    # Get the parent category (Events & Party Equipment)
    parent_category = Category.objects.get(slug='events-party-equipment')
    print(f"Parent category: {parent_category.name}")
    
    # Get the old Costumes & Props category
    try:
        old_category = Category.objects.get(slug='events-party-equipment-costumes-props')
        print(f"Found old category: {old_category.name} (ID: {old_category.id})")
        
        # Get listings in the old category
        listings_to_move = list(Listing.objects.filter(category=old_category))
        print(f"Found {len(listings_to_move)} listings to move")
        
        # Create new categories
        print("\nCreating new categories...")
        
        # 1. Wedding Dresses (საპატარძლო კაბები)
        wedding_dresses_cat = Category.objects.create(
            name='Wedding Dresses',
            slug='events-party-equipment-wedding-dresses',
            parent=parent_category,
            icon='bi-heart',
            description='Beautiful wedding dresses for your special day',
            order=5,
            is_active=True
        )
        print(f"Created: {wedding_dresses_cat.name} (ID: {wedding_dresses_cat.id})")
        
        # 2. Banquet Dresses & Costumes (საბანკეტო კაბები და კოსტუმები)
        banquet_costumes_cat = Category.objects.create(
            name='Banquet Dresses & Costumes',
            slug='events-party-equipment-banquet-dresses-costumes',
            parent=parent_category,
            icon='bi-person-dress',
            description='Elegant banquet dresses and costumes for special events',
            order=6,
            is_active=True
        )
        print(f"Created: {banquet_costumes_cat.name} (ID: {banquet_costumes_cat.id})")
        
        # Move listings to appropriate categories
        print("\nMoving listings...")
        for listing in listings_to_move:
            print(f"Moving listing: {listing.title}")
            # Since the existing listing is "საპატარძლო კაბა" (wedding dress), move it to Wedding Dresses
            if 'საპატარძლო' in listing.title.lower():
                listing.category = wedding_dresses_cat
                print(f"  -> Moved to Wedding Dresses")
            else:
                listing.category = banquet_costumes_cat
                print(f"  -> Moved to Banquet Dresses & Costumes")
            listing.save()
        
        # Delete the old category
        print(f"\nDeleting old category: {old_category.name}")
        old_category.delete()
        print("Old category deleted successfully!")
        
        print("\nCategory update completed successfully!")
        print(f"New categories created:")
        print(f"- Wedding Dresses (slug: events-party-equipment-wedding-dresses)")
        print(f"- Banquet Dresses & Costumes (slug: events-party-equipment-banquet-dresses-costumes)")
        
    except Category.DoesNotExist:
        print("Old 'Costumes & Props' category not found!")
        return False
    
    return True

if __name__ == '__main__':
    success = update_categories()
    if success:
        print("\n✅ All done!")
    else:
        print("\n❌ Update failed!")