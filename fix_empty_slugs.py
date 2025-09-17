#!/usr/bin/env python
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rentify_georgia.settings')
django.setup()

from listings.models import Listing
from django.utils.text import slugify
import re

# Find listings with empty slugs
empty_slug_listings = Listing.objects.filter(slug='')
print(f"Found {empty_slug_listings.count()} listings with empty slugs")

for listing in empty_slug_listings:
    print(f"Fixing listing ID {listing.id}: '{listing.title}'")
    
    # Generate slug manually since Georgian text might not work with standard slugify
    title = listing.title
    # Try standard slugify first
    base_slug = slugify(title)
    
    # If slugify returns empty (common with non-Latin scripts), create a fallback
    if not base_slug:
        # Create a slug using listing ID and transliterated title
        base_slug = f"listing-{listing.id}"
        print(f"  Standard slugify failed, using fallback: {base_slug}")
    
    # Ensure uniqueness
    slug = base_slug
    counter = 1
    while Listing.objects.filter(slug=slug).exclude(pk=listing.pk).exists():
        slug = f"{base_slug}-{counter}"
        counter += 1
    
    listing.slug = slug
    listing.save()
    print(f"  New slug: '{listing.slug}'")

print("Done!")