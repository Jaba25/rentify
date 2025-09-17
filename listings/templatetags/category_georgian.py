from django import template
from django.utils.translation import gettext

register = template.Library()

@register.filter
def translate_category_georgian(category_name):
    """Translate category names to Georgian using Django's translation system"""
    # First try Django's translation system
    translated = gettext(category_name)
    if translated != category_name:
        return translated
    
    # Fallback to manual translations for backward compatibility
    """Translate category names to Georgian"""
    translations = {
        # Parent Categories
        'Baby & Kids': 'ბავშვები და ბავშვობა',
        'Vehicles & Mobility': 'ტრანსპორტი და მობილობა',
        'Home & Living': 'სახლი და ყოფა',
        'Electronics & Tech': 'ელექტრონიკა და ტექნოლოგიები',
        'Events & Party Equipment': 'ღონისძიებები და წვეულებები',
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
        'Wedding Dresses': 'საპატარძლო კაბები',
        'Banquet Dresses & Costumes': 'საბანკეტო კაბები და კოსტიუმები',
        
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
        'Storage Solutions': 'შენახვის გადაწყვეტილებები',
        'Luggage': 'ბარგი',
        
        # Child Categories - Pets
        'Pet Care Equipment': 'შინაური ცხოველების მოვლის აღჭურვილობა',
        'Pet Carriers & Crates': 'შინაური ცხოველების გადამზიდავები და გალიები',
    }
    
    return translations.get(category_name, category_name)