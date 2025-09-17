#!/usr/bin/env python
import os
import re
import glob

def replace_in_file(file_path, replacements):
    """Replace text in a file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        
        # Apply all replacements
        for old_text, new_text in replacements.items():
            content = content.replace(old_text, new_text)
        
        # Only write if content changed
        if content != original_content:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
        return False
    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        return False

def rename_project():
    """Rename Kiro to Kiro throughout the project"""
    
    # Define all replacements
    replacements = {
        # English replacements
        "Kiro": "Kiro",
        "Kiro": "Kiro",
        "kiro": "kiro",
        "KIRO": "KIRO",
        
        # Email addresses
        "support@kirogeorgia.com": "support@kiro.ge",
        "safety@kirogeorgia.com": "safety@kiro.ge",
        
        # Georgian replacements
        "კირო": "კირო",
        "კირო": "კირო",
        "კიროს": "კიროს",
        "კიროზე": "კიროზე",
        "კიროში": "კიროში",
        
        # Project/module names
        "kiro_georgia": "kiro_georgia",
        
        # URLs and domains
        "kirogeorgia": "kiro",
    }
    
    # File patterns to process
    file_patterns = [
        "**/*.py",
        "**/*.html", 
        "**/*.po",
        "**/*.js",
        "**/*.css",
        "**/*.md",
        "**/*.txt",
        "**/*.json",
        "**/*.yml",
        "**/*.yaml"
    ]
    
    files_changed = 0
    total_files = 0
    
    print("🔄 Starting Kiro → Kiro rename process...")
    print("=" * 50)
    
    # Process all matching files
    for pattern in file_patterns:
        for file_path in glob.glob(pattern, recursive=True):
            # Skip certain directories/files
            if any(skip in file_path for skip in ['.git', '__pycache__', '.pyc', 'node_modules', '.mo']):
                continue
                
            total_files += 1
            if replace_in_file(file_path, replacements):
                files_changed += 1
                print(f"✅ Updated: {file_path}")
    
    print("=" * 50)
    print(f"📊 Summary:")
    print(f"   Total files processed: {total_files}")
    print(f"   Files changed: {files_changed}")
    print(f"   Files unchanged: {total_files - files_changed}")
    
    if files_changed > 0:
        print("\n🎉 Rename completed successfully!")
        print("📝 Next steps:")
        print("   1. Compile translations: python compile_translations.py")
        print("   2. Test the application")
        print("   3. Update any remaining references manually if needed")
    else:
        print("\n✅ No files needed updating (already renamed or no matches found)")

if __name__ == '__main__':
    rename_project()