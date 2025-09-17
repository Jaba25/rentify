#!/usr/bin/env python3
"""
Script to compile Django translation messages using polib
"""
import polib
import os

def compile_po_to_mo(po_file_path, mo_file_path):
    """Compile a .po file to .mo file"""
    try:
        # Load the .po file
        po = polib.pofile(po_file_path)
        
        # Save as .mo file
        po.save_as_mofile(mo_file_path)
        
        print(f"Successfully compiled {po_file_path} to {mo_file_path}")
        return True
    except Exception as e:
        print(f"Error compiling {po_file_path}: {e}")
        return False

def main():
    """Main function to compile all translation files"""
    locale_dir = "locale"
    
    # Find all .po files
    for root, dirs, files in os.walk(locale_dir):
        for file in files:
            if file.endswith('.po'):
                po_file_path = os.path.join(root, file)
                mo_file_path = po_file_path.replace('.po', '.mo')
                
                print(f"Compiling {po_file_path}...")
                compile_po_to_mo(po_file_path, mo_file_path)

if __name__ == "__main__":
    main()