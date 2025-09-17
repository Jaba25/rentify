#!/usr/bin/env python
import os

# Read the file and fix the corrupted entries
with open('locale/ka/LC_MESSAGES/django.po', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the last proper entry before corruption
last_good_line = 'msgstr "კიროს გამოყენებით, თქვენ აღიარებთ, რომ წაიკითხეთ, გაიგეთ და ეთანხმებით ამ მომსახურების პირობების შესრულებას."'

# Find where this line appears
pos = content.find(last_good_line)
if pos != -1:
    # Keep everything up to and including this line
    clean_content = content[:pos + len(last_good_line)]
    
    # Add the category translations properly
    clean_content += '''

# Category translations
msgid "Wedding Dresses"
msgstr "საპატარძლო კაბები"

msgid "Banquet Dresses & Costumes"
msgstr "საბანკეტო კაბები და კოსტიუმები"

msgid "Events & Party Equipment"
msgstr "ღონისძიებები და წვეულებები"
'''

    # Write the clean content back
    with open('locale/ka/LC_MESSAGES/django.po', 'w', encoding='utf-8') as f:
        f.write(clean_content)
    
    print("✅ Translation file fixed successfully!")
    print("Added Georgian translations for:")
    print("- Wedding Dresses → საპატარძლო კაბები")
    print("- Banquet Dresses & Costumes → საბანკეტო კაბები და კოსტიუმები") 
    print("- Events & Party Equipment → ღონისძიებები და წვეულებები")
else:
    print("❌ Could not find the reference line to fix the file")