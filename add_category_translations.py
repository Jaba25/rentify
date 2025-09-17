#!/usr/bin/env python
import os

# All category translations to add
translations = {
    # Parent Categories
    'Baby & Kids': 'ბავშვები და ბავშვობა',
    'Vehicles & Mobility': 'ტრანსპორტი და მობილობა',
    'Home & Living': 'სახლი და ყოფა',
    'Electronics & Tech': 'ელექტრონიკა და ტექნოლოგიები',
    'Business & Office': 'ბიზნესი და ოფისი',
    'Tools & Construction': 'ხელსაწყოები და მშენებლობა',
    'Outdoor & Adventure': 'გარე აქტივობები და თავგადასავალი',
    'Creative & Arts': 'შემოქმედება და ხელოვნება',
    'Storage & Moving': 'შენახვა და გადატანა',
    'Pets': 'შინაური ცხოველები',
    
    # Child Categories - Baby & Kids
    'Baby Items': 'ბავშვის ნივთები',
    'Kids Party Equipment': 'ბავშვების წვეულების აღჭურვილობა',
    'Toys & Entertainment': 'სათამაშოები და გართობა',
    
    # Child Categories - Vehicles & Mobility
    'Cars & Vans': 'მანქანები და მიკროავტობუსები',
    'Motorcycles': 'მოტოციკლები',
    'Bicycles': 'ველოსიპედები',
    'Trailers': 'მისაბმელები',
    'Electric Scooters': 'ელექტრო სკუტერები',
    'E-bikes': 'ელექტრო ველოსიპედები',
    
    # Child Categories - Home & Living
    'Furniture': 'ავეჯი',
    'Kitchen Appliances': 'სამზარეულოს ტექნიკა',
    'Cleaning Equipment': 'დასუფთავების აღჭურვილობა',
    'Heating & Cooling': 'გათბობა და გაგრილება',
    'Storage Solutions': 'შენახვის გადაწყვეტილებები',
    
    # Child Categories - Electronics & Tech
    'Electronics': 'ელექტრონიკა',
    'Audio Equipment': 'აუდიო აღჭურვილობა',
    'Cameras & Photography': 'კამერები და ფოტოგრაფია',
    'Smart Home': 'ჭკვიანი სახლი',
    'Travel Electronics': 'მოგზაურობის ელექტრონიკა',
    'Laptops & Computers': 'ლეპტოპები და კომპიუტერები',
    'Game Consoles': 'სათამაშო კონსოლები',
    'Projectors': 'პროექტორები',
    'Network Equipment': 'ქსელის აღჭურვილობა',
    'Smart Tech & IoT': 'ჭკვიანი ტექნოლოგიები და IoT',
    'VR Headsets': 'VR ყურსასმენები',
    'POS Systems': 'POS სისტემები',
    
    # Child Categories - Events & Party Equipment
    'Tables & Chairs': 'მაგიდები და სკამები',
    'Tents & Canopies': 'კარვები და ტენტები',
    'Event Lighting': 'ღონისძიების განათება',
    'DJ & Sound Systems': 'DJ და ხმის სისტემები',
    
    # Child Categories - Business & Office
    'Conference Equipment': 'საკონფერენციო აღჭურვილობა',
    'Presentation Tools': 'პრეზენტაციის ხელსაწყოები',
    'Printers & Scanners': 'პრინტერები და სკანერები',
    'Studio Equipment': 'სტუდიის აღჭურვილობა',
    'Trade Show Equipment': 'გამოფენის აღჭურვილობა',
    
    # Child Categories - Tools & Construction
    'Hand Tools': 'ხელის ხელსაწყოები',
    'Power Tools': 'ელექტრო ხელსაწყოები',
    'Construction Equipment': 'სამშენებლო აღჭურვილობა',
    'Ladders & Scaffolding': 'კიბეები და ხარაჩოები',
    'Safety Equipment': 'უსაფრთხოების აღჭურვილობა',
    'Generators': 'გენერატორები',
    'Heavy Machinery': 'მძიმე ტექნიკა',
    
    # Child Categories - Outdoor & Adventure
    'Camping Gear': 'კემპინგის აღჭურვილობა',
    'Hiking Equipment': 'ლაშქრობის აღჭურვილობა',
    'Water Sports': 'წყლის სპორტი',
    'Coolers & Ice Boxes': 'მაცივრები და ყინულის ყუთები',
    'Fishing Gear': 'თევზაობის აღჭურვილობა',
    
    # Child Categories - Creative & Arts
    'Art Supplies': 'ხელოვნების მასალები',
    'Sewing & Crafts': 'კერვა და ხელნაკეთობები',
    'Musical Instruments': 'მუსიკალური ინსტრუმენტები',
    
    # Child Categories - Storage & Moving
    'Moving Equipment': 'გადატანის აღჭურვილობა',
    'Luggage': 'ბარგი',
    
    # Child Categories - Pets
    'Pet Care Equipment': 'შინაური ცხოველების მოვლის აღჭურვილობა',
    'Pet Carriers & Crates': 'შინაური ცხოველების გადამზიდავები და გალიები',
}

def add_translations():
    print("Adding category translations to django.po...")
    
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
        f.write('\n# Additional category translations\n')
        f.write(new_translations)
    
    print(f"✅ Added {len(translations)} category translations to django.po")
    print("Categories added:")
    for english, georgian in translations.items():
        print(f"- {english} → {georgian}")

if __name__ == '__main__':
    add_translations()