#!/bin/bash

echo "🏠 Rentify Georgia Setup Script"
echo "==============================="

# Run migrations
echo "📋 Running database migrations..."
python manage.py makemigrations
python manage.py migrate

# Collect static files
echo "📁 Collecting static files..."
python manage.py collectstatic --noinput

# Create sample categories
echo "📂 Creating sample categories..."
python manage.py shell << EOF
from listings.models import Category

categories = [
    {'name': 'Electronics', 'slug': 'electronics', 'icon': 'laptop', 'description': 'Cameras, laptops, phones, gaming equipment'},
    {'name': 'Tools', 'slug': 'tools', 'icon': 'tools', 'description': 'Power tools, hand tools, construction equipment'},
    {'name': 'Vehicles', 'slug': 'vehicles', 'icon': 'car-front', 'description': 'Cars, bikes, scooters, motorcycles'},
    {'name': 'Sports', 'slug': 'sports', 'icon': 'bicycle', 'description': 'Bikes, gym equipment, outdoor gear'},
    {'name': 'Events', 'slug': 'events', 'icon': 'calendar-event', 'description': 'Party supplies, decorations, audio equipment'},
    {'name': 'Home & Garden', 'slug': 'home-garden', 'icon': 'house', 'description': 'Furniture, appliances, garden tools'},
    {'name': 'Photography', 'slug': 'photography', 'icon': 'camera', 'description': 'Cameras, lenses, lighting equipment'},
    {'name': 'Music', 'slug': 'music', 'icon': 'music-note', 'description': 'Instruments, recording equipment, speakers'},
]

created_count = 0
for cat_data in categories:
    category, created = Category.objects.get_or_create(
        slug=cat_data['slug'],
        defaults=cat_data
    )
    if created:
        created_count += 1
        print(f"Created category: {category.name}")

print(f"Created {created_count} new categories")
EOF

# Create sample FAQs
echo "❓ Creating sample FAQs..."
python manage.py shell << EOF
from core.models import FAQ

faqs = [
    {
        'question': 'How does Rentify work?',
        'answer': 'Rentify is a peer-to-peer rental platform. You can browse items, send booking requests, and coordinate pickup or delivery with the owner.',
        'order': 1
    },
    {
        'question': 'Is it safe to rent from strangers?',
        'answer': 'We have a verification system, user reviews, and security deposits to ensure safe transactions. Always meet in public places for pickup.',
        'order': 2
    },
    {
        'question': 'What if an item gets damaged?',
        'answer': 'Each listing has damage policies and security deposits. Report any damage immediately and work with the owner to resolve it.',
        'order': 3
    },
    {
        'question': 'How do payments work?',
        'answer': 'Payments are processed securely through our platform. Security deposits are held during the rental period.',
        'order': 4
    },
    {
        'question': 'Can I cancel a booking?',
        'answer': 'Yes, you can cancel bookings before the start date. Check the specific cancellation policy for each listing.',
        'order': 5
    }
]

created_count = 0
for faq_data in faqs:
    faq, created = FAQ.objects.get_or_create(
        question=faq_data['question'],
        defaults=faq_data
    )
    if created:
        created_count += 1

print(f"Created {created_count} new FAQs")
EOF

echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Create a superuser: python manage.py createsuperuser"
echo "2. Start the development server: python manage.py runserver"
echo "3. Visit http://localhost:8000 to see your site"
echo "4. Visit http://localhost:8000/admin to manage content" 