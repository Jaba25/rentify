from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from listings.models import Listing, Review
import random


class Command(BaseCommand):
    help = 'Add sample reviews to listings for testing'

    def handle(self, *args, **options):
        # Sample review data
        sample_reviews = [
            {
                'rating': 5,
                'comment': 'Excellent item! Worked perfectly for my project. The owner was very helpful and responsive.'
            },
            {
                'rating': 4,
                'comment': 'Good quality item, exactly as described. Would rent again.'
            },
            {
                'rating': 5,
                'comment': 'Amazing experience! The item was in perfect condition and saved me a lot of money.'
            },
            {
                'rating': 3,
                'comment': 'Item was okay, served its purpose. Could have been cleaner.'
            },
            {
                'rating': 4,
                'comment': 'Great rental experience. Item worked well and pickup was smooth.'
            },
            {
                'rating': 5,
                'comment': 'Outstanding! This rental saved my event. Highly recommend this owner.'
            },
        ]

        # Get some listings and users
        listings = Listing.objects.filter(status='active')[:5]
        users = User.objects.all()[:3]

        if not listings.exists():
            self.stdout.write(self.style.ERROR('No active listings found'))
            return

        if not users.exists():
            self.stdout.write(self.style.ERROR('No users found'))
            return

        created_count = 0
        for listing in listings:
            # Add 2-3 reviews per listing
            num_reviews = random.randint(2, 3)
            selected_users = random.sample(list(users), min(num_reviews, len(users)))
            
            for user in selected_users:
                # Skip if user is the owner or already reviewed
                if user == listing.owner or Review.objects.filter(listing=listing, reviewer=user).exists():
                    continue
                    
                review_data = random.choice(sample_reviews)
                Review.objects.create(
                    listing=listing,
                    reviewer=user,
                    rating=review_data['rating'],
                    comment=review_data['comment'],
                    is_approved=True
                )
                created_count += 1

        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {created_count} sample reviews')
        )