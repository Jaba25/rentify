#!/usr/bin/env python
import os

# Contact page translations to add
translations = {
    # Contact page main translations
    "Contact Us - Kiro": "დაგვიკავშირდით - კირო",
    "Get in Touch": "დაგვიკავშირდით",
    "We're here to help! Send us a message and we'll respond within 24 hours.": "ჩვენ აქ ვართ დასახმარებლად! გამოგვიგზავნეთ შეტყობინება და 24 საათში გიპასუხებთ.",
    "Send us a Message": "გამოგვიგზავნეთ შეტყობინება",
    "Your Name": "თქვენი სახელი",
    "Email Address": "ელ-ფოსტის მისამართი",
    "Subject": "თემა",
    "Send Message": "შეტყობინების გაგზავნა",
    "Contact Information": "საკონტაქტო ინფორმაცია",
    "123 Rustaveli Avenue": "რუსთაველის გამზირი 123",
    "Tbilisi, Georgia": "თბილისი, საქართველო",
    "Business Hours": "სამუშაო საათები",
    "Monday - Friday: 9:00 AM - 6:00 PM": "ორშაბათი - პარასკევი: 9:00 - 18:00",
    "Saturday: 10:00 AM - 4:00 PM": "შაბათი: 10:00 - 16:00",
    "Sunday: Closed": "კვირა: დახურულია",
    "Follow Us": "გამოგვყევით",
    "Frequently Asked Questions": "ხშირად დასმული კითხვები",
    "Quick answers to common questions": "სწრაფი პასუხები ხშირ კითხვებზე",
    "How do I list my item?": "როგორ განვათავსო ჩემი ნივთი?",
    "Simply click 'List an Item' in the top menu, fill out the form with your item details, upload photos, and set your price. Your listing will be live immediately!": "უბრალოდ დააჭირეთ 'ნივთის განთავსება' ზედა მენიუში, შეავსეთ ფორმა თქვენი ნივთის დეტალებით, ატვირთეთ ფოტოები და დააყენეთ ფასი. თქვენი განცხადება მაშინვე გაქვეყნდება!",
    "Is it safe to rent items?": "უსაფრთხოა ნივთების ქირაობა?",
    "Yes! We verify all users and provide damage protection for qualifying rentals. We also have a review system to help you make informed decisions.": "დიახ! ჩვენ ვამოწმებთ ყველა მომხმარებელს და ვაწვდით ზიანისგან დაცვას კვალიფიციური ქირაობისთვის. ასევე გვაქვს მიმოხილვის სისტემა, რომ დაგეხმაროთ ინფორმირებული გადაწყვეტილების მიღებაში.",
    "How do payments work?": "როგორ მუშაობს გადახდები?",
    "All payments are processed securely through our platform. Renters pay upfront, and owners receive payment after successful completion of the rental.": "ყველა გადახდა უსაფრთხოდ მუშავდება ჩვენი პლატფორმის მეშვეობით. მქირავებლები წინასწარ იხდიან, ხოლო მფლობელები იღებენ გადახდას ქირაობის წარმატებული დასრულების შემდეგ.",
    "What if an item gets damaged?": "რა მოხდება, თუ ნივთი დაზიანდება?",
    "We provide damage protection for qualifying rentals. Report any damage immediately, and we'll help resolve the situation fairly for both parties.": "ჩვენ ვაწვდით ზიანისგან დაცვას კვალიფიციური ქირაობისთვის. მიაწოდეთ ინფორმაცია ნებისმიერი ზიანის შესახებ დაუყოვნებლივ და ჩვენ დაგეხმარებით სიტუაციის სამართლიანად მოგვარებაში ორივე მხარისთვის.",
    
    # Contact form category choices
    "General Inquiry": "ზოგადი მოთხოვნა",
    "Technical Support": "ტექნიკური მხარდაჭერა",
    "Billing Question": "ბილინგის კითხვა",
    "Partnership Inquiry": "პარტნიორობის მოთხოვნა",
    "Feedback": "უკუკავშირი",
    "Other": "სხვა",
}

def add_translations():
    print("Adding contact page translations to django.po...")
    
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
        f.write('\n# Contact page translations\n')
        f.write(new_translations)
    
    print(f"✅ Added {len(translations)} contact page translations to django.po")

if __name__ == '__main__':
    add_translations()