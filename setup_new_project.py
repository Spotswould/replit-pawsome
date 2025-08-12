#!/usr/bin/env python3
"""
Setup script for new Pawsome Training project
Run this in your new 'pawsome' Replit project to copy all necessary files
"""

import os
import shutil

# List of files and directories to copy to new project
files_to_copy = [
    'app.py',
    'main.py', 
    'models.py',
    'routes.py',
    'replit_auth.py',
    'pyproject.toml',
    'replit.md',
    '.replit',
    'templates/',
    'static/',
    'attached_assets/'
]

print("Pawsome Training - Project Setup Guide")
print("="*50)
print()
print("To set up your new 'pawsome' project:")
print()
print("1. Create a new Replit project named 'pawsome'")
print("2. Copy these files from your current project:")
print()

for file_item in files_to_copy:
    print(f"   - {file_item}")

print()
print("3. Install dependencies:")
print("   Run: pip install -r requirements.txt")
print()
print("4. Set up environment variables:")
print("   - DATABASE_URL (PostgreSQL)")
print("   - SESSION_SECRET")
print()
print("5. Deploy the project")
print()
print("Your new domain will be: https://pawsome-hillierjim.replit.app/")
print()
print("Note: All your data and appointments will be preserved")
print("once you copy the database or migrate the data.")