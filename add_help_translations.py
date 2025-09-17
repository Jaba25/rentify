#!/usr/bin/env python
import os

# Help page translations to add
translations = {
    # Help page main translations
    "Help Center - Kiro": "დახმარების ცენტრი - კირო",
    "How can we help you?": "როგორ შეგვიძლია დაგეხმაროთ?",
    "Find answers to common questions or get in touch with our support team": "იპოვეთ პასუხები ხშირ კითხვებზე ან დაუკავშირდით ჩვენს მხარდაჭერის გუნდს",
    "Search for help...": "დახმარების ძებნა...",
    
    # Help categories
    "Getting Started": "დაწყება",
    "Learn how to create an account and start renting": "ისწავლეთ როგორ შექმნათ ანგარიში და დაიწყოთ ქირაობა",
    "Learn More": "მეტის გაგება",
    "Listing Items": "ნივთების განთავსება",
    "How to list your items and manage your listings": "როგორ განათავსოთ თქვენი ნივთები და მართოთ განცხადებები",
    "Booking & Renting": "დაჯავშნა და ქირაობა",
    "Everything about booking and renting items": "ყველაფერი ნივთების დაჯავშნისა და ქირაობის შესახებ",
    "Payments & Billing": "გადახდები და ბილინგი",
    "Payment methods, billing, and refunds": "გადახდის მეთოდები, ბილინგი და ანაზღაურება",
    
    # FAQ section
    "Quick answers to the most common questions": "სწრაფი პასუხები ყველაზე ხშირ კითხვებზე",
    
    # Getting Started FAQs
    "How do I create an account?": "როგორ შევქმნა ანგარიში?",
    "Click 'Sign Up' in the top menu, fill in your details, and verify your email address. You can also sign up using your Google or Facebook account for faster registration.": "დააჭირეთ 'რეგისტრაცია' ზედა მენიუში, შეავსეთ თქვენი მონაცემები და დაადასტურეთ ელ-ფოსტის მისამართი. ასევე შეგიძლიათ დარეგისტრირდეთ Google ან Facebook ანგარიშით სწრაფი რეგისტრაციისთვის.",
    "Is Kiro free to use?": "უფასოა თუ არა კიროს გამოყენება?",
    "Yes! Creating an account and browsing items is completely free. We only charge a small service fee when you successfully complete a rental transaction.": "დიახ! ანგარიშის შექმნა და ნივთების დათვალიერება სრულიად უფასოა. ჩვენ მხოლოდ მცირე სერვისის საფასურს ვიღებთ, როდესაც წარმატებით დაასრულებთ ქირაობის ტრანზაქციას.",
    "What areas do you serve?": "რომელ რეგიონებში მუშაობთ?",
    "We currently serve major cities across Georgia including Tbilisi, Batumi, Kutaisi, and other locations. Check the location filter when browsing to see items available in your area.": "ამჟამად ჩვენ ვმუშაობთ საქართველოს მთავარ ქალაქებში, მათ შორის თბილისი, ბათუმი, ქუთაისი და სხვა ლოკაციები. შეამოწმეთ ლოკაციის ფილტრი დათვალიერებისას, რომ ნახოთ თქვენს რეგიონში ხელმისაწვდომი ნივთები.",
    
    # Listing Items FAQs
    "What can I rent out on Kiro?": "რას შემიძლია გავაქირავო კიროზე?",
    "You can rent out almost anything! From electronics and tools to party equipment and vehicles. Items must be legal, safe, and in good working condition. Check our prohibited items list for restrictions.": "თითქმის ყველაფრის გაქირავება შეგიძლიათ! ელექტრონიკიდან და ხელსაწყოებიდან დაწყებული წვეულების აღჭურვილობითა და ტრანსპორტით დამთავრებული. ნივთები უნდა იყოს კანონიერი, უსაფრთხო და კარგ მუშა მდგომარეობაში. შეამოწმეთ ჩვენი აკრძალული ნივთების სია შეზღუდვებისთვის.",
    "How do I set the right price for my item?": "როგორ დავაყენო სწორი ფასი ჩემი ნივთისთვის?",
    "Research similar items on our platform and consider factors like item value, demand, and rental duration. Start with competitive pricing and adjust based on booking frequency.": "გამოიკვლიეთ მსგავსი ნივთები ჩვენს პლატფორმაზე და გაითვალისწინეთ ისეთი ფაქტორები, როგორიცაა ნივთის ღირებულება, მოთხოვნა და ქირაობის ხანგრძლივობა. დაიწყეთ კონკურენტული ფასებით და შეცვალეთ დაჯავშნის სიხშირის მიხედვით.",
    "Do I need insurance for my items?": "სჭირდება თუ არა დაზღვევა ჩემი ნივთებისთვის?",
    "We provide basic damage protection for qualifying rentals. However, we recommend checking with your insurance provider about coverage for rental activities.": "ჩვენ ვაწვდით ძირითად ზიანისგან დაცვას კვალიფიციური ქირაობისთვის. თუმცა, ჩვენ გირჩევთ შეამოწმოთ თქვენს სადაზღვევო კომპანიასთან ქირაობის აქტივობების დაფარვის შესახებ.",
    
    # Booking & Renting FAQs
    "How do I book an item?": "როგორ დავჯავშნო ნივთი?",
    "Find the item you want, click 'Request to Rent', fill in your rental dates and details, then submit your request. The owner will review and respond to your booking request.": "იპოვეთ სასურველი ნივთი, დააჭირეთ 'ქირაობის მოთხოვნა', შეავსეთ ქირაობის თარიღები და დეტალები, შემდეგ გაგზავნეთ თქვენი მოთხოვნა. მფლობელი განიხილავს და უპასუხებს თქვენს დაჯავშნის მოთხოვნას.",
    "What happens after I submit a booking request?": "რა ხდება დაჯავშნის მოთხოვნის გაგზავნის შემდეგ?",
    "The item owner will receive your request and can either approve or decline it. You'll get a notification with their decision. If approved, you can proceed with payment.": "ნივთის მფლობელი მიიღებს თქვენს მოთხოვნას და შეძლებს მის დამტკიცებას ან უარყოფას. მიიღებთ შეტყობინებას მათი გადაწყვეტილების შესახებ. დამტკიცების შემთხვევაში, შეგიძლიათ გააგრძელოთ გადახდით.",
    "Can I cancel a booking?": "შემიძლია თუ არა დაჯავშნის გაუქმება?",
    "Yes, you can cancel bookings according to our cancellation policy. Cancellation terms may vary depending on how far in advance you cancel.": "დიახ, შეგიძლიათ გააუქმოთ დაჯავშნები ჩვენი გაუქმების პოლიტიკის მიხედვით. გაუქმების პირობები შეიძლება განსხვავდებოდეს იმისდა მიხედვით, თუ რამდენად წინასწარ აუქმებთ.",
    
    # Payments & Billing FAQs
    "What payment methods do you accept?": "რომელ გადახდის მეთოდებს იღებთ?",
    "We accept major credit cards, debit cards, and bank transfers. All payments are processed securely through our platform.": "ჩვენ ვიღებთ მთავარ საკრედიტო ბარათებს, სადებეტო ბარათებს და საბანკო გადარიცხვებს. ყველა გადახდა უსაფრთხოდ მუშავდება ჩვენი პლატფორმის მეშვეობით.",
    "When do I get paid as an owner?": "როდის მივიღებ გადახდას, როგორც მფლობელი?",
    "Payment is released to owners after the successful completion of the rental period and confirmation that the item was returned in good condition.": "გადახდა გაიცემა მფლობელებისთვის ქირაობის პერიოდის წარმატებული დასრულების შემდეგ და დადასტურების შემდეგ, რომ ნივთი კარგ მდგომარეობაში დაბრუნდა.",
    "What are the service fees?": "რა არის სერვისის საფასურები?",
    "We charge a small service fee on completed transactions to cover platform costs, payment processing, and customer support. Fees are clearly displayed before you confirm any booking.": "ჩვენ ვიღებთ მცირე სერვისის საფასურს დასრულებულ ტრანზაქციებზე პლატფორმის ხარჯების, გადახდის დამუშავებისა და მომხმარებელთა მხარდაჭერის დასაფარად. საფასურები ნათლად არის ნაჩვენები ნებისმიერი დაჯავშნის დადასტურებამდე.",
    
    # Additional sections
    "Additional Questions": "დამატებითი კითხვები",
    "Still need help?": "კვლავ გჭირდებათ დახმარება?",
    "Can't find what you're looking for? Our support team is here to help!": "ვერ პოულობთ რასაც ეძებთ? ჩვენი მხარდაჭერის გუნდი აქ არის დასახმარებლად!",
    "Contact Support": "მხარდაჭერასთან დაკავშირება",
    "Email Us": "გამოგვიგზავნეთ ელ-ფოსტა",
}

def add_translations():
    print("Adding help page translations to django.po...")
    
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
        f.write('\n# Help page translations\n')
        f.write(new_translations)
    
    print(f"✅ Added {len(translations)} help page translations to django.po")

if __name__ == '__main__':
    add_translations()