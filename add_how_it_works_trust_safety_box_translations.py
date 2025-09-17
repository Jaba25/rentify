#!/usr/bin/env python3
import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rentify_georgia.settings')
django.setup()

from django.core.management import execute_from_command_line

# Georgian translations for How it Works and Trust & Safety pages
translations = [
    # How it Works - For Renters section
    ("Advanced filters", "გაფართოებული ფილტრები"),
    ("Location-based search", "ლოკაციაზე დაფუძნებული ძიება"),
    ("Photo galleries", "ფოტო გალერეები"),
    ("Instant booking", "მყისიერი დაჯავშნა"),
    ("Flexible dates", "მოქნილი თარიღები"),
    ("Special requests", "სპეციალური მოთხოვნები"),
    ("Secure payments", "უსაფრთხო გადახდები"),
    ("Protection guarantee", "დაცვის გარანტია"),
    ("Easy refunds", "მარტივი ანაზღაურება"),
    ("Flexible pickup", "მოქნილი აღება"),
    ("Delivery options", "მიტანის ვარიანტები"),
    ("Rate & review", "შეფასება და მიმოხილვა"),
    
    # How it Works - For Owners section
    ("Professional tools", "პროფესიონალური ხელსაწყოები"),
    ("Pricing guidance", "ფასების მითითებები"),
    ("Easy editing", "მარტივი რედაქტირება"),
    ("Verified renters", "გადამოწმებული მქირავნები"),
    ("Request management", "მოთხოვნების მართვა"),
    ("Communication tools", "კომუნიკაციის ხელსაწყოები"),
    ("ID verification", "პირადობის დამადასტურებელი მოწმობის გადამოწმება"),
    ("Damage protection", "დაზიანების დაცვა"),
    ("Pickup tracking", "აღების თვალყურის დევნება"),
    ("Automatic payment", "ავტომატური გადახდა"),
    ("Fast payouts", "სწრაფი გადახდები"),
    ("Earnings tracking", "შემოსავლების თვალყურის დევნება"),
    
    # How it Works - Safety & Trust section
    ("Identity Verification", "პირადობის დამადასტურება"),
    ("All users verify their identity with government-issued ID", "ყველა მომხმარებელი ადასტურებს თავის პირადობას სახელმწიფო მოწმობით"),
    ("Secure Payments", "უსაფრთხო გადახდები"),
    ("All payments processed through encrypted, secure systems", "ყველა გადახდა მუშავდება დაშიფრული, უსაფრთხო სისტემების მეშვეობით"),
    ("Damage Protection", "დაზიანების დაცვა"),
    ("Security deposits and insurance protect against damage", "საგარანტიო თანხები და დაზღვევა იცავს დაზიანებისგან"),
    ("24/7 Support", "24/7 მხარდაჭერა"),
    ("Our team is available around the clock to help resolve issues", "ჩვენი გუნდი ხელმისაწვდომია მთელი დღე-ღამის განმავლობაში პრობლემების გადასაჭრელად"),
    
    # How it Works - Getting Started section
    ("Free to join", "უფასო რეგისტრაცია"),
    ("No subscription fees", "არ არის გამოწერის საფასური"),
    ("Start earning today", "დაიწყეთ შემოსავლის მიღება დღესვე"),
    
    # How it Works - FAQ section
    ("How do I know if a renter is trustworthy?", "როგორ ვიცოდე, რომ მქირავნე სანდოა?"),
    ("All renters must verify their identity with government-issued ID. You can also check their profile, reviews from other owners, and booking history before accepting a request.", "ყველა მქირავნე უნდა დაადასტუროს თავისი პირადობა სახელმწიფო მოწმობით. ასევე შეგიძლიათ შეამოწმოთ მათი პროფილი, სხვა მფლობელების მიმოხილვები და დაჯავშნის ისტორია მოთხოვნის მიღებამდე."),
    ("What happens if an item gets damaged?", "რა ხდება, თუ ნივთი დაზიანდება?"),
    ("Security deposits cover minor damages. For major issues, our damage protection policy and support team will help resolve disputes fairly and quickly.", "საგარანტიო თანხები ფარავს მცირე დაზიანებებს. მნიშვნელოვანი პრობლემების შემთხვევაში, ჩვენი დაზიანების დაცვის პოლიტიკა და მხარდაჭერის გუნდი დაგეხმარებათ დავების სამართლიანად და სწრაფად გადაჭრაში."),
    ("How much can I earn renting out my items?", "რამდენს შემიძლია ვიშოვო ჩემი ნივთების გაქირავებით?"),
    ("Popular items like cameras, tools, and outdoor gear can earn ₾20-100+ per day. Our pricing tool helps you set competitive rates.", "პოპულარული ნივთები, როგორიცაა კამერები, ხელსაწყოები და გარე აღჭურვილობა, შეიძლება დღეში ₾20-100+ მოიტანოს. ჩვენი ფასების ხელსაწყო დაგეხმარებათ კონკურენტული ტარიფების დაყენებაში."),
    ("How quickly do I get paid?", "რამდენად სწრაფად მივიღებ ანაზღაურებას?"),
    ("Payments are processed automatically 24 hours after the item is returned and confirmed to be in good condition. Funds typically reach your account within 1-3 business days.", "გადახდები მუშავდება ავტომატურად 24 საათის შემდეგ, რაც ნივთი დაბრუნდება და დადასტურდება კარგ მდგომარეობაში. თანხები ჩვეულებრივ 1-3 სამუშაო დღეში მიაღწევს თქვენს ანგარიშს."),
    
    # Trust & Safety - Overview section
    ("Verified Users", "გადამოწმებული მომხმარებლები"),
    ("All users must verify their identity with government-issued ID and complete profile verification before participating.", "ყველა მომხმარებელი უნდა დაადასტუროს თავისი პირადობა სახელმწიფო მოწმობით და დაასრულოს პროფილის გადამოწმება მონაწილეობამდე."),
    ("All transactions are processed through encrypted, PCI-compliant payment systems with full fraud protection.", "ყველა ტრანზაქცია მუშავდება დაშიფრული, PCI-თან თავსებადი გადახდის სისტემების მეშვეობით სრული თაღლითობისგან დაცვით."),
    ("Our dedicated support team is available around the clock to help resolve any issues or concerns.", "ჩვენი ერთგული მხარდაჭერის გუნდი ხელმისაწვდომია მთელი დღე-ღამის განმავლობაში ნებისმიერი პრობლემის ან შეშფოთების გადასაჭრელად."),
    
    # Trust & Safety - User Verification section
    ("Required Verification:", "საჭირო გადამოწმება:"),
    ("Government-issued ID:", "სახელმწიფო მოწმობა:"),
    ("Passport, National ID, or Driver's License", "პასპორტი, პირადობის მოწმობა ან მართვის მოწმობა"),
    ("Phone Number:", "ტელეფონის ნომერი:"),
    ("SMS verification for account security", "SMS გადამოწმება ანგარიშის უსაფრთხოებისთვის"),
    ("Email Address:", "ელ-ფოსტის მისამართი:"),
    ("Verified email for secure communications", "გადამოწმებული ელ-ფოსტა უსაფრთხო კომუნიკაციისთვის"),
    ("Profile Information:", "პროფილის ინფორმაცია:"),
    ("Complete profile with real name and photo", "სრული პროფილი ნამდვილი სახელით და ფოტოთი"),
    ("Verified users display a blue checkmark badge and have access to premium features.", "გადამოწმებული მომხმარებლები აჩვენებენ ლურჯ ნიშნულს და მათ აქვთ წვდომა პრემიუმ ფუნქციებზე."),
    
    # Trust & Safety - Payment Security section
    ("PCI Compliance", "PCI შესაბამისობა"),
    ("Full compliance with Payment Card Industry standards", "სრული შესაბამისობა გადახდის ბარათების ინდუსტრიის სტანდარტებთან"),
    ("SSL Encryption", "SSL დაშიფვრა"),
    ("256-bit SSL encryption for all data transmission", "256-ბიტიანი SSL დაშიფვრა ყველა მონაცემის გადაცემისთვის"),
    ("Fraud Protection", "თაღლითობისგან დაცვა"),
    ("Advanced fraud detection and prevention systems", "თაღლითობის გამოვლენისა და პრევენციის გაფართოებული სისტემები"),
    ("Secure Escrow", "უსაფრთხო ესკროუ"),
    ("Payments held securely until rental completion", "გადახდები უსაფრთხოდ ინახება იჯარის დასრულებამდე"),
    ("We never store your full credit card information on our servers.", "ჩვენ არასოდეს ვინახავთ თქვენი საკრედიტო ბარათის სრულ ინფორმაციას ჩვენს სერვერებზე."),
    
    # Trust & Safety - Damage Protection section
    ("For Owners", "მფლობელებისთვის"),
    ("Security deposits for all rentals", "საგარანტიო თანხები ყველა იჯარისთვის"),
    ("Damage protection up to item value", "დაზიანების დაცვა ნივთის ღირებულებამდე"),
    ("Photo documentation requirements", "ფოტო დოკუმენტაციის მოთხოვნები"),
    ("Fast claims processing", "სწრაფი პრეტენზიების დამუშავება"),
    ("24/7 dispute resolution support", "24/7 დავების გადაჭრის მხარდაჭერა"),
    ("For Renters", "მქირავნებისთვის"),
    ("Protection against false damage claims", "ცრუ დაზიანების პრეტენზიებისგან დაცვა"),
    ("Clear damage assessment process", "დაზიანების შეფასების მკაფიო პროცესი"),
    ("Only pay for actual damages", "გადაიხადეთ მხოლოდ რეალური დაზიანებისთვის"),
    ("Independent damage evaluation", "დამოუკიდებელი დაზიანების შეფასება"),
    ("Appeal process for disputes", "დავების გასაჩივრების პროცესი"),
    
    # Trust & Safety - Community Guidelines section
    ("Respectful Communication", "პატივისცემით კომუნიკაცია"),
    ("Treat all community members with respect and courtesy. Harassment, discrimination, or abusive language will not be tolerated.", "მოეპყარით ყველა საზოგადოების წევრს პატივისცემითა და თავაზიანობით. შევიწროება, დისკრიმინაცია ან შეურაცხმყოფელი ენა არ იქნება ტოლერირებული."),
    ("Use respectful language in all communications", "გამოიყენეთ პატივისცემით ენა ყველა კომუნიკაციაში"),
    ("Respond to messages promptly and professionally", "უპასუხეთ შეტყობინებებს სწრაფად და პროფესიონალურად"),
    ("Be honest and transparent in all dealings", "იყავით პატიოსანი და გამჭვირვალე ყველა ურთიერთობაში"),
    ("Accurate Listings", "ზუსტი განცხადებები"),
    ("Provide accurate, honest descriptions and recent photos of your items. Misrepresentation is grounds for account suspension.", "მიაწოდეთ ზუსტი, პატიოსანი აღწერები და თქვენი ნივთების ბოლოდრო��ნდელი ფოტოები. არასწორი წარმოდგენა არის ანგარიშის შეჩერების საფუძველი."),
    ("Use recent, high-quality photos", "გამოიყენეთ ბოლოდროინდელი, მაღალი ხარისხის ფოტოები"),
    ("Describe condition honestly and thoroughly", "აღწერეთ მდგომარეობა პატიოსნად და სრულყოფილად"),
    ("Update listings when item condition changes", "განაახლეთ განცხადებები, როდესაც ნივთის მდგომარეობა იცვლება"),
    ("Include all relevant details and specifications", "ჩართეთ ყველა შესაბამისი დეტალი და სპეციფიკაცია"),
    ("Reliable Booking", "საიმედო დაჯავშნა"),
    ("Honor your commitments and be punctual for all pickups and returns. Cancellations should be made as early as possible.", "პატივი ეცით თქვენს ვალდებულებებს და იყავით პუნქტუალური ყველა აღებისა და დაბრუნებისთვის. გაუქმებები უნდა გაკეთდეს რაც შეიძლება ადრე."),
    ("Arrive on time for scheduled meetups", "მოაღწიეთ დროზე დაგეგმილ შეხვედრებზე"),
    ("Provide advance notice for any changes", "მიაწოდეთ წინასწარი შეტყობინება ნებისმიერი ცვლილებისთვის"),
    ("Cancel bookings at least 24 hours in advance when possible", "გააუქმეთ დაჯავშნები მინიმუმ 24 საათით ადრე, როდესაც ეს შესაძლებელია"),
    ("Communicate any delays immediately", "დაუყოვნებლივ შეატყობინეთ ნებისმიერი დაგვიანება"),
    ("Safe Transactions", "უსაფრთხო ტრანზაქციები"),
    ("Always transact through the platform and meet in safe, public locations. Never share personal financial information.", "ყოველთვის განახორციელეთ ტრანზაქციები პლატფორმის მეშვეობით და შეხვდით უსაფრთხო, საჯარო ადგილებში. არასოდეს გაუზიაროთ პირადი ფინანსური ინფორმაცია."),
    ("Use only the platform's payment system", "გამოიყენეთ მხოლოდ პლატფორმის გადახდის სისტემა"),
    ("Meet in public, well-lit locations", "შეხვდით საჯარო, კარგად განათებულ ადგილებში"),
    ("Verify identity before handover", "გადაამოწმეთ პირადობა გადაცემამდე"),
    ("Report suspicious behavior immediately", "დაუყოვნებლივ მოახსენეთ ეჭვმიტანილი ქცევის შესახებ"),
    
    # Trust & Safety - Report Issues section
    ("Emergency Hotline: +995 32 XXX XXXX", "საგანგებო ხაზი: +995 32 XXX XXXX"),
    ("safety@kirogeorgia.com", "safety@kirogeorgia.com"),
    
    # Trust & Safety - Insurance section
    ("Legal Compliance", "იურიდიული შესაბამისობა"),
    ("Licensed and regulated in Georgia", "ლიცენზირებული და რეგულირებული საქართველოში"),
    ("GDPR compliant data protection", "GDPR-ის შესაბამისი მონაცემთა დაცვა"),
    ("Regular security audits", "რეგულარული უსაფრთხოების აუდიტები"),
    ("Transparent terms and policies", "გამჭვირვალე პირობები და პოლიტიკა"),
    ("Insurance Coverage", "დაზღვევის დაფარვა"),
    ("Liability insurance for all transactions", "პასუხისმგებლობის დაზღვევა ყველა ტრანზაქციისთვის"),
    ("Property damage coverage", "ქონების დაზიანების დაფარვა"),
    ("Third-party insurance verification", "მესამე მხარის დაზღვევის გადამოწმება"),
    ("Professional mediation services", "პროფესიონალური შუამავლობის სერვისები"),
]

def add_translations():
    """Add Georgian translations to django.po file"""
    po_file_path = 'locale/ka/LC_MESSAGES/django.po'
    
    if not os.path.exists(po_file_path):
        print(f"Error: {po_file_path} not found!")
        return
    
    # Read existing content
    with open(po_file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Add new translations
    new_entries = []
    for english, georgian in translations:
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
        
        print(f"\nAdded {len(new_entries)} new translations to {po_file_path}")
        
        # Compile translations
        print("Compiling translations...")
        execute_from_command_line(['manage.py', 'compilemessages'])
        print("Translations compiled successfully!")
    else:
        print("No new translations to add.")

if __name__ == '__main__':
    add_translations()