from django import template
from django.utils.translation import get_language

register = template.Library()

# Category translations mapping
CATEGORY_TRANSLATIONS = {
    # Parent Categories
    'Tools & Equipment': 'ხელსაწყოები და აღჭურვილობა',
    'Electronics': 'ელექტრონიკა',
    'Vehicles & Transportation': 'ტრანსპორტი',
    'Events & Parties': 'ღონისძიებები და წვეულებები',
    'Outdoor & Adventure': 'გარე აქტივობა',
    'Home & Living': 'სახლი და ყოფა',
    'Business & Office': 'ბიზნესი და ოფისი',
    'Creative & Arts': 'შემოქმედება და ხელოვნება',
    'Baby Items': 'ბავშვის ნივთები',
    'Cars & Vans': 'მანქანები და ფურგონები',
    'Construction & Heavy Duty': 'მშენებლობა და მძიმე ტექნიკა',
    'Coolers & Ice Boxes': 'მაცივრები და ყინულის ყუთები',
    'Costumes & Props': 'კოსტიუმები და რეკვიზიტი',
    'DJ & Sound Systems': 'DJ და ხმის სისტემები',
    'E-bikes': 'ელექტრო ველოსიპედები',
    'Electric Scooters': 'ელექტრო სკუტერები',
    'Event Lighting': 'ღონისძიების განათება',
    'Fishing Gear': 'თევზაობის ნივთები',
    'Game Consoles': 'სათამაშო კონსოლები',
    'Garden Tools': 'ბაღის ხელსაწყოები',
    'Generators': 'გენერატორები',
    'Heating & Cooling': 'გათბობა და გაგრილება',
    'Heavy Machinery': 'მძიმე ტექნიკა',
    'Hiking Equipment': 'ფეხით მოგზაურობის აღჭურვილობა',
    'Kids Party Equipment': 'ბავშვების წვეულების აღჭურვილობა',
    'Kitchen Appliances': 'სამზარეულოს ტექნიკა',
    'Ladders & Scaffolding': 'კიბეები და საშენი ხარაშები',
    'Laptops & Computers': 'ლეპტოპები და კომპიუტერები',
    'Luggage': 'ბარგი',
    'Moving Equipment': 'გადატანის აღჭურვილობა',
    'Network Equipment': 'ქსელის აღჭურვილობა',
    'POS Systems': 'POS სისტემები',
    'Pet Care Equipment': 'შინაური ცხოველების მოვლის აღჭურვილობა',
    'Pet Carriers & Crates': 'შინაური ცხოველების გადამზიდი ყუთები',
    'Pets': 'შინაური ცხოველები',
    'Presentation Tools': 'პრეზენტაციის ხელსაწყოები',
    'Projectors': 'პროექტორები',
    'Sewing & Crafts': 'კერვა და ხელნაკეთობები',
    
    # Child Categories - Tools & Equipment
    'Power Tools': 'ელექტრო ხელსაწყოები',
    'Hand Tools': 'ხელის ხელსაწყოები',
    'Construction Equipment': 'სამშენებლო აღჭურვილობა',
    'Safety Equipment': 'უსაფრთხოების აღჭურვილობა',
    
    # Child Categories - Electronics
    'Cameras & Photography': 'კამერები და ფოტოგრაფია',
    'Audio Equipment': 'აუდიო აღჭურვილობა',
    'Smart Home': 'ჭკვიანი სახლი',
    
    # Child Categories - Vehicles & Transportation
    'Bicycles': 'ველოსიპედები',
    'Motorcycles': 'მოტოციკლები',
    'Trailers': 'მისაბმელები',
    
    # Child Categories - Events & Parties
    'Tents & Canopies': 'კარვები და ტენტები',
    'Tables & Chairs': 'მაგიდები და სკამები',
    
    # Child Categories - Outdoor & Adventure
    'Camping Gear': 'კემპინგის აღჭურვილობა',
    'Water Sports': 'წყლის სპორტი',
    
    # Child Categories - Home & Living
    'Furniture': 'ავეჯი',
    'Cleaning Equipment': 'გაწმენდის აღჭურვილობა',
    
    # Child Categories - Creative & Arts
    'Musical Instruments': 'მუსიკალური ინსტრუმენტები',
    'Art Supplies': 'სამხატვრო მასალები',
}

@register.filter
def translate_category(category_name):
    """
    Translates category names to Georgian if the current language is Georgian.
    Returns the original name if no translation exists or language is not Georgian.
    """
    current_language = get_language()
    
    # Only translate if current language is Georgian
    if current_language == 'ka':
        return CATEGORY_TRANSLATIONS.get(category_name, category_name)
    
    return category_name 