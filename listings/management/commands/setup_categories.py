from django.core.management.base import BaseCommand
from django.utils.text import slugify
from listings.models import Category


class Command(BaseCommand):
    help = 'Set up the new category structure'

    def handle(self, *args, **options):
        # Clear existing categories
        Category.objects.all().delete()
        
        # Define the new category structure
        categories = {
            'Baby & Kids': {
                'order': 1,
                'icon': 'bi-baby',
                'children': [
                    'Baby Items',
                    'Kids Party Equipment',
                    'Toys & Entertainment'
                ]
            },
            'Vehicles & Mobility': {
                'order': 2,
                'icon': 'bi-car-front',
                'children': [
                    'Cars & Vans',
                    'Motorcycles',
                    'Bicycles',
                    'Trailers',
                    'Electric Scooters',
                    'E-bikes'
                ]
            },
            'Home & Living': {
                'order': 3,
                'icon': 'bi-house',
                'children': [
                    'Furniture',
                    'Kitchen Appliances',
                    'Cleaning Equipment',
                    'Heating & Cooling',
                    'Storage Solutions'
                ]
            },
            'Electronics & Tech': {
                'order': 4,
                'icon': 'bi-laptop',
                'children': [
                    'Electronics',
                    'Audio Equipment',
                    'Cameras & Photography',
                    'Smart Home',
                    'Travel Electronics',
                    'Laptops & Computers',
                    'Game Consoles',
                    'Projectors',
                    'Network Equipment',
                    'Smart Tech & IoT',
                    'VR Headsets',
                    'POS Systems'
                ]
            },
            'Events & Party Equipment': {
                'order': 5,
                'icon': 'bi-balloon',
                'children': [
                    'Tables & Chairs',
                    'Tents & Canopies',
                    'Event Lighting',
                    'DJ & Sound Systems',
                    'Costumes & Props'
                ]
            },
            'Business & Office': {
                'order': 6,
                'icon': 'bi-briefcase',
                'children': [
                    'Conference Equipment',
                    'Presentation Tools',
                    'Printers & Scanners',
                    'Studio Equipment',
                    'Trade Show Equipment'
                ]
            },
            'Tools & Construction': {
                'order': 7,
                'icon': 'bi-tools',
                'children': [
                    'Hand Tools',
                    'Power Tools',
                    'Construction Equipment',
                    'Ladders & Scaffolding',
                    'Safety Equipment',
                    'Generators',
                    'Heavy Machinery'
                ]
            },
            'Outdoor & Adventure': {
                'order': 8,
                'icon': 'bi-tree',
                'children': [
                    'Camping Gear',
                    'Hiking Equipment',
                    'Water Sports',
                    'Coolers & Ice Boxes',
                    'Fishing Gear'
                ]
            },
            'Creative & Arts': {
                'order': 9,
                'icon': 'bi-palette',
                'children': [
                    'Art Supplies',
                    'Sewing & Crafts',
                    'Musical Instruments'
                ]
            },
            'Storage & Moving': {
                'order': 10,
                'icon': 'bi-box',
                'children': [
                    'Moving Equipment',
                    'Storage Solutions',
                    'Luggage'
                ]
            },
            'Pets': {
                'order': 11,
                'icon': 'bi-heart',
                'children': [
                    'Pet Care Equipment',
                    'Pet Carriers & Crates'
                ]
            }
        }

        # Create parent categories and their children
        for parent_name, parent_data in categories.items():
            # Create parent category
            parent_slug = slugify(parent_name)
            parent_category = Category.objects.create(
                name=parent_name,
                slug=parent_slug,
                icon=parent_data['icon'],
                order=parent_data['order'],
                is_active=True
            )
            
            self.stdout.write(f"Created parent category: {parent_name}")
            
            # Create child categories
            for i, child_name in enumerate(parent_data['children']):
                child_slug = slugify(f"{parent_name}-{child_name}")
                child_category = Category.objects.create(
                    name=child_name,
                    slug=child_slug,
                    parent=parent_category,
                    order=i + 1,
                    is_active=True
                )
                self.stdout.write(f"  - Created child category: {child_name}")

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully created {Category.objects.count()} categories'
            )
        )