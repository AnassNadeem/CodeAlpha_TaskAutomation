"""
Task Automation Toolkit - Command Line Interface
Main entry point for the application.
"""

import sys
from pathlib import Path

from automations.file_organizer import organize_files
from automations.email_extractor import extract_emails
from automations.web_title_scraper import scrape_web_title
from gui.app import launch_gui


def display_menu():
    """Display the main menu."""
    print("\n" + "=" * 50)
    print("Task Automation Toolkit")
    print("=" * 50)
    print("1. File Organizer")
    print("2. Email Extractor")
    print("3. Web Title Scraper")
    print("4. Launch GUI")
    print("5. Exit")
    print("=" * 50)


def handle_file_organizer():
    """Handle file organizer option."""
    print("\nFile Organizer")
    print("-" * 30)
    source_dir = input("Enter source directory path: ").strip()
    
    if not source_dir:
        print("Error: Source directory cannot be empty.")
        return
    
    destination_dir = input("Enter destination directory (press Enter for default): ").strip()
    if not destination_dir:
        destination_dir = None
    
    print("\nOrganizing files...")
    success, message = organize_files(source_dir, destination_dir)
    print(message)


def handle_email_extractor():
    """Handle email extractor option."""
    print("\nEmail Extractor")
    print("-" * 30)
    input_file = input("Enter input file path: ").strip()
    
    if not input_file:
        print("Error: Input file path cannot be empty.")
        return
    
    output_file = input("Enter output file path (press Enter for default): ").strip()
    if not output_file:
        output_file = None
    
    print("\nExtracting emails...")
    success, message, count = extract_emails(input_file, output_file)
    print(message)


def handle_web_scraper():
    """Handle web scraper option."""
    print("\nWeb Title Scraper")
    print("-" * 30)
    url = input("Enter URL: ").strip()
    
    if not url:
        print("Error: URL cannot be empty.")
        return
    
    output_file = input("Enter output file path (press Enter for default): ").strip()
    if not output_file:
        output_file = None
    
    print("\nScraping web page...")
    success, message, title = scrape_web_title(url, output_file)
    print(message)
    if success and title:
        print(f"Title: {title}")


def main():
    """Main CLI loop."""
    while True:
        display_menu()
        choice = input("\nSelect an option (1-5): ").strip()
        
        if choice == "1":
            handle_file_organizer()
        elif choice == "2":
            handle_email_extractor()
        elif choice == "3":
            handle_web_scraper()
        elif choice == "4":
            print("\nLaunching GUI...")
            launch_gui()
        elif choice == "5":
            print("\nExiting...")
            sys.exit(0)
        else:
            print("\nInvalid option. Please select 1-5.")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()

