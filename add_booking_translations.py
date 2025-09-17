#!/usr/bin/env python3
import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rentify_georgia.settings')
django.setup()

from django.core.management import execute_from_command_line

# Georgian translations for booking system
booking_translations = [
    # Booking status
    ("Pending Approval", "დამტკიცების მოლოდინში"),
    ("Confirmed", "დადასტურებული"),
    ("Active Rental", "აქტიური იჯარა"),
    ("Completed", "დასრულებული"),
    ("Cancelled", "გაუქმებული"),
    ("Disputed", "სადავო"),
    
    # Payment status
    ("Payment Pending", "გადახდის მოლოდინში"),
    ("Paid", "გადახდილი"),
    ("Refunded", "ანაზღაურებული"),
    ("Partially Refunded", "ნაწილობრივ ანაზღაურებული"),
    
    # Booking form and details
    ("Book this item", "ამ ნივთის დაჯავშნა"),
    ("Select dates", "აირჩიეთ თარიღები"),
    ("Start date", "დაწყების თარიღი"),
    ("End date", "დასრულების თარიღი"),
    ("Rental period", "იჯარის პერიოდი"),
    ("Total days", "სულ დღეები"),
    ("Daily rate", "დღიური ტარიფი"),
    ("Subtotal", "ქვეჯამი"),
    ("Service fee", "სერვისის საფასური"),
    ("Security deposit", "საგარანტიო თანხა"),
    ("Delivery fee", "მიტანის საფასური"),
    ("Total amount", "სრული თანხა"),
    ("Special instructions", "სპეციალური ინსტრუქციები"),
    ("Pickup address", "აღების მისამართი"),
    ("Delivery address", "მიტანის მისამართი"),
    ("Phone number", "ტელეფონის ნომერი"),
    ("Rental reason", "იჯარის მიზეზი"),
    
    # Booking actions
    ("Request booking", "დაჯავშნის მოთხოვნა"),
    ("Confirm booking", "დაჯავშნის დადასტურება"),
    ("Cancel booking", "დაჯავშნის გაუქმება"),
    ("Complete rental", "იჯარის დასრულება"),
    ("Leave review", "მიმოხილვის დატოვება"),
    ("Contact owner", "მფლობელთან კონტაქტი"),
    ("View booking", "დაჯავშნის ნახვა"),
    ("Edit booking", "დაჯავშნის რედაქტირება"),
    
    # Availability
    ("Available", "ხელმისაწვდომი"),
    ("Not available", "მიუწვდომელი"),
    ("Currently rented", "ამჟამად იჯარით გაცემული"),
    ("Booked", "დაჯავშნილი"),
    ("Available from", "ხელმისაწვდომი"),
    ("Available until", "ხელმისაწვდომი"),
    ("Next available", "შემდეგი ხელმისაწვდომი"),
    ("Check availability", "ხელმისაწვდომობის შემოწმება"),
    ("Selected dates are not available", "არჩეული თარიღები მიუწვდომელია"),
    ("This item is currently rented", "ეს ნივთი ამჟამად იჯარით გაცემულია"),
    
    # Booking messages
    ("Booking request sent", "დაჯავშნის მოთხოვნა გაგზავნილია"),
    ("Booking confirmed", "დაჯავშნა დადასტურდა"),
    ("Booking cancelled", "დაჯავშნა გაუქმდა"),
    ("Payment completed", "გადახდა დასრულდა"),
    ("Rental started", "იჯარა დაიწყო"),
    ("Rental completed", "იჯარა დასრულდა"),
    ("Thank you for your booking", "გმადლობთ დაჯავშნისთვის"),
    ("Your booking has been approved", "თქვენი დაჯავშნა დამტკიცდა"),
    ("Your booking has been declined", "თქვენი დაჯავშნა უარყოფილია"),
    
    # Booking validation messages
    ("End date must be after start date", "დასრულების თარიღი უნდა იყოს დაწყების თარიღის შემდეგ"),
    ("Start date cannot be in the past", "დაწყების თარიღი არ შეიძლება იყოს წარსულში"),
    ("Minimum rental period is", "მინიმალური იჯარის პერიოდია"),
    ("Maximum rental period is", "მაქსიმალური იჯარის პერიოდია"),
    ("days", "დღე"),
    ("day", "დღე"),
    
    # Booking details page
    ("Booking Details", "დაჯავშნის დეტალები"),
    ("Booking ID", "დაჯავშნის ID"),
    ("Booking Status", "დაჯავშნის სტატუსი"),
    ("Payment Status", "გადახდის სტატუსი"),
    ("Booking Date", "დაჯავშნის თარიღი"),
    ("Rental Dates", "იჯარის თარიღები"),
    ("Item Details", "ნივთის დეტალები"),
    ("Owner Information", "მფლობელის ინფორმაცია"),
    ("Renter Information", "მქირავნის ინფორმაცია"),
    ("Pricing Breakdown", "ფასების დაშლა"),
    ("Booking History", "დაჯავშნის ისტორია"),
    ("Messages", "შეტყობინებები"),
    ("Send message", "შეტყობინების გაგზავნა"),
    ("Type your message", "ჩაწერეთ თქვენი შეტყობინება"),
    
    # Calendar and date picker
    ("Select start date", "აირჩიეთ დაწყების თარიღი"),
    ("Select end date", "აირჩიეთ დასრულების თარიღი"),
    ("Unavailable dates", "მიუწვდომელი თარიღები"),
    ("Today", "დღეს"),
    ("Clear dates", "თარიღების გასუფთავება"),
    ("Apply dates", "თარიღების გამოყენება"),
    
    # Pricing display
    ("per day", "დღეში"),
    ("per week", "კვირაში"),
    ("Includes", "მოიცავს"),
    ("Excludes", "არ მოიცავს"),
    ("Price breakdown", "ფასის დაშლა"),
    ("Base price", "ძირითადი ფასი"),
    ("Additional fees", "დამატებითი საფასურები"),
    ("Total cost", "სრული ღირებულება"),
    ("You pay", "თქვენ იხდით"),
    ("Owner receives", "მფლობელი იღებს"),
    
    # Booking confirmation
    ("Confirm your booking", "დაადასტურეთ თქვენი დაჯავშნა"),
    ("Review booking details", "გადახედეთ დაჯავშნის დეტალებს"),
    ("Terms and conditions", "წესები და პირობები"),
    ("I agree to the terms", "ვეთანხმები წესებს"),
    ("Proceed to payment", "გადახდაზე გადასვლა"),
    ("Booking summary", "დაჯავშნის შეჯამება"),
    ("Final step", "ბოლო ნაბიჯი"),
    
    # Error messages
    ("Booking failed", "დაჯავშნა ვერ მოხერხდა"),
    ("Payment failed", "გადახდა ვერ მოხერხდა"),
    ("Invalid dates selected", "არჩეულია არასწორი თარიღები"),
    ("Item not available", "ნივთი მიუწვდომელია"),
    ("Booking not found", "დაჯავშნა ვერ მოიძებნა"),
    ("Access denied", "წვდომა აკრძალულია"),
    ("Something went wrong", "რაღაც არასწორად მოხდა"),
    ("Please try again", "გთხოვთ სცადოთ ხელახლა"),
    
    # Success messages
    ("Booking successful", "დაჯავშნა წარმატებული"),
    ("Payment successful", "გადახდა წარმატებული"),
    ("Booking updated", "დაჯავშნა განახლდა"),
    ("Message sent", "შეტყობინება გაიგზავნა"),
    ("Review submitted", "მიმოხილვა წარდგენილია"),
    
    # Booking list/management
    ("My Bookings", "ჩემი დაჯავშნები"),
    ("Upcoming Bookings", "მომავალი დაჯავშნები"),
    ("Past Bookings", "წარსული დაჯავშნები"),
    ("Active Rentals", "აქტიური იჯარები"),
    ("No bookings found", "დაჯავშნები ვერ მოიძებნა"),
    ("Filter bookings", "დაჯავშნების ფილტრაცია"),
    ("All statuses", "ყველა სტატუსი"),
    ("Sort by", "დალაგება"),
    ("Date created", "შექმნის თარიღი"),
    ("Start date", "დაწყების თარიღი"),
    ("Total amount", "სრული თანხა"),
]

def add_booking_translations():
    """Add Georgian translations for booking system to django.po file"""
    po_file_path = 'locale/ka/LC_MESSAGES/django.po'
    
    if not os.path.exists(po_file_path):
        print(f"Error: {po_file_path} not found!")
        return
    
    # Read existing content
    with open(po_file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Add new translations
    new_entries = []
    for english, georgian in booking_translations:
        # Check if translation already exists
        if f'msgid "{english}"' not in content:
            new_entries.append(f'\nmsgid "{english}"\nmsgstr "{georgian}"')
            print(f"Adding: {english} -> {georgian}")
        else:
            print(f"Already exists: {english}")
    
    if new_entries:
        # Add new entries before the last line
        content = content.rstrip() + '\n' + '\n'.join(new_entries) + '\n'
        
        # Write back to file
        with open(po_file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"\nAdded {len(new_entries)} new booking translations to {po_file_path}")
        
        # Compile translations using our custom compiler
        print("Compiling translations...")
        try:
            import polib
            po = polib.pofile(po_file_path)
            po.save_as_mofile('locale/ka/LC_MESSAGES/django.mo')
            print("Translations compiled successfully!")
        except ImportError:
            print("Installing polib...")
            import subprocess
            subprocess.check_call(['pip', 'install', 'polib'])
            import polib
            po = polib.pofile(po_file_path)
            po.save_as_mofile('locale/ka/LC_MESSAGES/django.mo')
            print("Translations compiled successfully!")
        except Exception as e:
            print(f"Compilation error: {e}")
            print("You may need to restart the server to see changes.")
    else:
        print("No new translations to add.")

if __name__ == '__main__':
    add_booking_translations()