#!/usr/bin/env python
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rentify_georgia.settings')
django.setup()

from django.utils import translation
from django.utils.translation import gettext
from listings.models import Category

def find_missing_translations():
    print("Finding categories missing Georgian translations...")
    
    # Activate Georgian language
    translation.activate('ka')
    
    # Get all categories
    categories = Category.objects.all().order_by('parent_id', 'name')
    
    missing_translations = []
    
    for category in categories:
        # Test if translation exists
        translated = gettext(category.name)
        if translated == category.name:  # No translation found
            missing_translations.append(category.name)
    
    print(f"\nFound {len(missing_translations)} categories missing Georgian translations:")
    for name in missing_translations:
        print(f"- {name}")
    
    return missing_translations

if __name__ == '__main__':
    missing = find_missing_translations()
    
    if missing:
        print(f"\n📝 Need to add {len(missing)} translations to django.po")
    else:
        print("\n✅ All categories have Georgian translations!")