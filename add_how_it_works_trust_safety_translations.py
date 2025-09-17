#!/usr/bin/env python
import os

# How it Works and Trust & Safety page translations
translations = {
    # How it Works page
    "How it Works - Kiro": "როგორ მუშაობს - კირო",
    "How Kiro Works": "როგორ მუშაობს კირო",
    "Discover how our platform makes renting and sharing items safe, simple, and rewarding for everyone in Georgia.": "აღმოაჩინეთ როგორ ხდის ჩვენი პლატფორმა ნივთების ქირაობასა და გაზიარებას უსაფრთხო, მარტივ და სასარგებლო საქართველოში ყველასთვის.",
    "Start Renting": "ქირაობის დაწყება",
    
    # For Renters section
    "For Renters": "მქირავებლებისთვის",
    "Find exactly what you need, when you need it": "იპოვეთ ზუსტად ის რაც გჭირდებათ, როდესაც გჭირდებათ",
    
    "1. Search & Browse": "1. ძებნა და დათვალიერება",
    "Use our advanced search to find items by category, location, or keywords. Filter by price, availability, and ratings.": "გამოიყენეთ ჩვენი გაფართოებული ძებნა ნივთების საპოვნელად კატეგორიის, ლოკაციის ან საკვანძო სიტყვების მიხედვით. გაფილტრეთ ფასის, ხელმისაწვდომობისა და რეიტინგის მიხედვით.",
    "Advanced filters": "გაფართოებული ფილტრები",
    "Location-based search": "ლოკაციაზე დაფუძნებული ძებნა",
    "Photo galleries": "ფოტო გალერეები",
    
    "2. Book Your Item": "2. დაჯავშნეთ თქვენი ნივთი",
    "Select your dates, add special instructions, and submit your booking request. The owner will review and approve.": "აირჩიეთ თქვენი თარიღები, დაამატეთ სპეციალური ინსტრუქციები და გაგზავნეთ დაჯავშნის მოთხოვნა. მფლობელი განიხილავს და დაამტკიცებს.",
    "Instant booking": "მყისიერი დაჯავშნა",
    "Flexible dates": "მოქნილი თარიღები",
    "Special requests": "სპეციალური მოთხოვნები",
    
    "3. Secure Payment": "3. უსაფრთხო გადახდა",
    "Pay securely through our platform. Your payment is protected and only released after successful pickup.": "გადაიხადეთ უსაფრთხოდ ჩვენი პლატფორმის მეშვეობით. თქვენი გადახდა დაცულია და გაიცემა მხოლოდ წარმატებული აღების შემდეგ.",
    "Secure payments": "უსაფრთხო გადახდები",
    "Protection guarantee": "დაცვის გარანტია",
    "Easy refunds": "მარტივი ანაზღაურება",
    
    "4. Pickup & Enjoy": "4. აღება და სარგებლობა",
    "Coordinate pickup with the owner, enjoy your rental, and return it in good condition. Leave a review!": "შეათანხმეთ აღება მფლობელთან, ისარგებლეთ თქვენი ქირაობით და დააბრუნეთ კარგ მდგომარეობაში. დატოვეთ მიმოხილვა!",
    "Flexible pickup": "მოქნილი აღება",
    "Delivery options": "მიწოდების ვარიანტები",
    "Rate & review": "შეფასება და მიმოხილვა",
    
    # For Item Owners section
    "For Item Owners": "ნივთების მფლობელებისთვის",
    "Turn your unused items into income streams": "გადააქციეთ თქვენი გამოუყენებელი ნივთები შემოსავლის წყაროებად",
    
    "1. List Your Item": "1. განათავსეთ თქვენი ნივთი",
    "Take great photos, write a detailed description, set your price, and publish your listing in minutes.": "გადაიღეთ შესანიშნავი ფოტოები, დაწერეთ დეტალური აღწერა, დააყენეთ ფასი და გამოაქვეყნეთ თქვენი განცხადება წუთებში.",
    "Professional tools": "პროფესიონალური ხელსაწყოები",
    "Pricing guidance": "ფასწარმოების მითითებები",
    "Easy editing": "მარტივი რედაქტირება",
    
    "2. Get Bookings": "2. მიიღეთ დაჯავშნები",
    "Receive booking requests from verified renters. Review requests and approve the ones that work for you.": "მიიღეთ დაჯავშნის მოთხოვნები გადამოწმებული მქირავებლებისგან. განიხილეთ მოთხოვნები და დაამტკიცეთ ისინი, რომლებიც თქვენთვის შესაფერისია.",
    "Verified renters": "გადამოწმებული მქირავებლები",
    "Request management": "მოთხოვნების მართვა",
    "Communication tools": "კომუნიკაციის ხელსაწყოები",
    
    "3. Meet & Handover": "3. შეხვედრა და გადაცემა",
    "Coordinate with the renter for pickup. Check ID, explain usage, and confirm the condition before handover.": "შეათანხმეთ მქირავებელთან აღებისთვის. შეამოწმეთ პირადობა, ახსენით გამოყენება და დაადასტურეთ მდგომარეობა გადაცემამდე.",
    "ID verification": "პირადობის დადასტურება",
    "Damage protection": "ზიანისგან დაცვა",
    "Pickup tracking": "აღების თვალყურის დევნება",
    
    "4. Get Paid": "4. მიიღეთ გადახდა",
    "Receive payment automatically when the item is returned. Build your reputation with reviews and ratings.": "მიიღეთ გადახდა ავტომატურად, როდესაც ნივთი დაბრუნდება. ააშენეთ თქვენი რეპუტაცია მიმოხილვებითა და რეიტინგებით.",
    "Automatic payment": "ავტომატური გადახდა",
    "Fast payouts": "სწრაფი გადახდები",
    "Earnings tracking": "შემოსავლების თვალყურის დევნება"
}de
f add_translations():
    print("Adding How it Works and Trust & Safety translations to django.po...")
    
    # Prepare the translation entries
    translation_entries = []
    for english, georgian in translations.items():
        translation_entries.append(f'msgid "{english}"')
        translation_entries.append(f'msgstr "{georgian}"')
        translation_entries.append('')  # Empty line between entries
    
    # Join all entries
    new_translations = '\n'.join(translation_entries)
    
    # Append to the django.po file
    with open('locale/ka/LC_MESSAGES/django.po', 'a', encoding='utf-8') as f:
        f.write('\n# How it Works and Trust & Safety page translations\n')
        f.write(new_translations)
    
    print(f"✅ Added {len(translations)} translations to django.po")

if __name__ == '__main__':
    add_translations()