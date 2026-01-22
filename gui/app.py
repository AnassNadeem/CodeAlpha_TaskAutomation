"""
GUI Application for Task Automation Toolkit
"""

import tkinter as tk
from tkinter import filedialog, simpledialog
from pathlib import Path
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from automations.file_organizer import organize_files
from automations.email_extractor import extract_emails
from automations.web_title_scraper import scrape_web_title


class TaskAutomationGUI:
    """Main GUI application class."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Task Automation Toolkit")
        self.root.geometry("500x400")
        self.root.resizable(False, False)
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the user interface components."""
        bg_color = "#f5f5f5"
        accent_color = "#2c3e50"
        self.root.configure(bg=bg_color)
        
        header_frame = tk.Frame(self.root, bg=bg_color, pady=30)
        header_frame.pack(fill=tk.X)
        
        header_label = tk.Label(
            header_frame,
            text="Task Automation Toolkit",
            font=("Arial", 18, "bold"),
            bg=bg_color,
            fg=accent_color
        )
        header_label.pack()
        
        button_frame = tk.Frame(self.root, bg=bg_color, pady=20)
        button_frame.pack(fill=tk.BOTH, expand=True, padx=40)
        
        button_style = {
            "font": ("Arial", 11),
            "bg": accent_color,
            "fg": "white",
            "activebackground": "#34495e",
            "activeforeground": "white",
            "relief": tk.FLAT,
            "cursor": "hand2",
            "pady": 12
        }
        
        file_org_btn = tk.Button(
            button_frame,
            text="File Organizer",
            command=self.handle_file_organizer,
            **button_style
        )
        file_org_btn.pack(fill=tk.X, pady=8)
        
        email_ext_btn = tk.Button(
            button_frame,
            text="Email Extractor",
            command=self.handle_email_extractor,
            **button_style
        )
        email_ext_btn.pack(fill=tk.X, pady=8)
        
        web_scraper_btn = tk.Button(
            button_frame,
            text="Web Title Scraper",
            command=self.handle_web_scraper,
            **button_style
        )
        web_scraper_btn.pack(fill=tk.X, pady=8)
        
        status_frame = tk.Frame(self.root, bg=bg_color, pady=20)
        status_frame.pack(fill=tk.X, padx=40, pady=(0, 20))
        
        self.status_label = tk.Label(
            status_frame,
            text="Ready",
            font=("Arial", 9),
            bg=bg_color,
            fg="#555555",
            wraplength=420,
            justify=tk.LEFT
        )
        self.status_label.pack()
    
    def update_status(self, message: str, is_error: bool = False):
        """Update the status label with a message."""
        color = "#d32f2f" if is_error else "#2e7d32"
        self.status_label.config(text=message, fg=color)
    
    def handle_file_organizer(self):
        """Handle file organizer button click."""
        source_dir = filedialog.askdirectory(title="Select Source Directory")
        if not source_dir:
            return
        
        destination_dir = filedialog.askdirectory(title="Select Destination Directory (Cancel to use default)")
        if not destination_dir:
            destination_dir = None
        
        self.update_status("Organizing files...", False)
        self.root.update()
        
        success, message = organize_files(source_dir, destination_dir)
        self.update_status(message, not success)
    
    def handle_email_extractor(self):
        """Handle email extractor button click."""
        input_file = filedialog.askopenfilename(
            title="Select Input File",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if not input_file:
            return
        
        output_file = filedialog.asksaveasfilename(
            title="Save Extracted Emails As",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if not output_file:
            output_file = None
        
        self.update_status("Extracting emails...", False)
        self.root.update()
        
        success, message, count = extract_emails(input_file, output_file)
        self.update_status(message, not success)
    
    def handle_web_scraper(self):
        """Handle web scraper button click."""
        url = simpledialog.askstring(
            "Web Title Scraper",
            "Enter URL:"
        )
        if not url:
            return
        
        output_file = filedialog.asksaveasfilename(
            title="Save Web Titles As",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if not output_file:
            output_file = None
        
        self.update_status("Scraping web page...", False)
        self.root.update()
        
        success, message, title = scrape_web_title(url, output_file)
        self.update_status(message, not success)


def launch_gui():
    """Launch the GUI application."""
    root = tk.Tk()
    app = TaskAutomationGUI(root)
    root.mainloop()


if __name__ == "__main__":
    launch_gui()

