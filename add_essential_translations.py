#!/usr/bin/env python
import os

# Essential How it Works and Trust & Safety translations
translations = {
    "How it Works - Kiro": "როგორ მუშაობს - კირო",
    "How Kiro Works": "როგორ მუშაობს კირო", 
    "Start Renting": "ქირაობის დაწყება",
    "For Renters": "მქირავებლებისთვის",
    "For Item Owners": "ნივთების მფლობელებისთვის",
    "1. Search & Browse": "1. ძებნა და დათვალიერება",
    "2. Book Your Item": "2. დაჯავშნეთ თქვენი ნივთი", 
    "3. Secure Payment": "3. უსაფრთხო გადახდა",
    "4. Pickup & Enjoy": "4. აღება და სარგებლობა",
    "1. List Your Item": "1. განათავსეთ თქვენი ნივთი",
    "2. Get Bookings": "2. მიიღეთ დაჯავშნები",
    "3. Meet & Handover": "3. შეხვედრა და გადაცემა", 
    "4. Get Paid": "4. მიიღეთ გადახდა",
    "Trust & Safety - Kiro": "ნდობა და უსაფრთხოება - კირო",
    "Trust & Safety": "ნდობა და უსაფრთხოება",
    "Get Verified": "გადამოწმება",
    "Get Help": "დახმარების მიღება",
    "Verified Users": "გადამოწმებული მომხმარებლები",
    "User Verification": "მომხმარებლის ვერიფიკაცია",
    "Payment Security": "გადახდის უსაფრთხოება",
    "Damage Protection": "ზიანისგან დაცვა",
    "Community Guidelines": "საზოგადოების წესები",
    "Report Safety Concerns": "უსაფრთხოების შეშფოთების მოხსენება",
    "Report Issue": "საკითხის მოხსენება",
    "Ready to Get Started?": "მზად ხართ დასაწყებად?",
    "Create Account": "ანგარიშის შექმნა",
    "Browse Items": "ნივთების დათვალიერება"
}

def add_translations():
    print("Adding essential How it Works and Trust & Safety translations...")
    
    translation_entries = []
    for english, georgian in translations.items():
        translation_entries.append(f'msgid "{english}"')
        translation_entries.append(f'msgstr "{georgian}"')
        translation_entries.append('')
    
    new_translations = '\n'.join(translation_entries)
    
    with open('locale/ka/LC_MESSAGES/django.po', 'a', encoding='utf-8') as f:
        f.write('\n# How it Works and Trust & Safety essential translations\n')
        f.write(new_translations)
    
    print(f"✅ Added {len(translations)} translations to django.po")

if __name__ == '__main__':
    add_translations()