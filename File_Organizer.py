# -*- coding: utf-8 -*-
"""
Created on Tue Sep  9 17:21:45 2025

This script organizes files on the user's Desktop into folders
based on their file extensions (e.g., images, documents, videos, etc.).
"""

import os
import shutil
# Define the path to the Desktop directory
directory = os.path.join(os.path.expanduser("~"),"Desktop")
# Mapping of folder categories to a list of file extensions
file_type_mapping = { 
    "images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "documents": [".pdf", ".doc", ".docx", ".txt", ".odt"], 
    "videos": [".mp4", ".mov", ".avi", ".mkv"], 
    "audio": [".mp3", ".wav", ".flac"],
    "archives": [".zip", ".rar", ".7z"],
    "executables": [".exe", ".msi"], 
    }
# Loop over all items in the Desktop directory
for filename in os.listdir(directory):
    file_path = os.path.join(directory, filename)
    # Process only files (skip folders)
    if os.path.isfile(file_path):
        # Extract the file extension and make it lowercase
        extension = os.path.splitext(filename)[1].lower()
        
        # Find which category this extension belongs to
        folder_name = None
        for category, extensions in file_type_mapping.items():
            if extension in extensions:
                folder_name = category
                break
        
        if folder_name:
            # Create the category folder if it doesn't exist
            folder_path = os.path.join(directory, folder_name)
            os.makedirs(folder_path, exist_ok=True)
            
            # Move file to its categorized folder
            destination_path = os.path.join(folder_path, filename)
            shutil.move(file_path, destination_path)
            
            print(f"Moved '{filename}' to '{folder_name}' folder.")
        else:
            # If file extension is not in mapping, skip it
            print(f"Skipped '{filename}'. Unknown file extension.")

print("✅ File Organization Completed.")