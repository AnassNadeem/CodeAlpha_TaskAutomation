# Task Automation Toolkit

A professional Python automation toolkit that streamlines common repetitive tasks through both command-line and graphical interfaces. Built with clean architecture principles and production-ready code quality.

## Problem Statement

Repetitive tasks such as organizing files, extracting information from text, and scraping web data consume valuable time. This toolkit automates these processes with a unified interface, allowing users to choose between CLI and GUI based on their preference and workflow.

## Features

- **File Organizer**: Automatically organizes files by extension into separate folders
- **Email Extractor**: Extracts unique email addresses from text files using regex
- **Web Title Scraper**: Fetches and saves web page titles with timestamps
- **Dual Interface**: Access automations via CLI or GUI
- **Clean Architecture**: Modular design with separation of concerns
- **Error Handling**: Comprehensive error handling with user-friendly messages

## Architecture Overview

The project follows a clean architecture pattern with clear separation between presentation and business logic:

```
[ GUI Layer (Tkinter) ]
[ CLI Layer (main.py) ]
        ↓
[ Automation Logic Modules ]
        ↓
[ OS / Files / Web ]
```

The automation modules are independent and can be used by both CLI and GUI without modification.

## Folder Structure

```
CodeAlpha_TaskAutomation/
│
├── automations/
│   ├── __init__.py
│   ├── file_organizer.py      # File organization logic
│   ├── email_extractor.py     # Email extraction logic
│   └── web_title_scraper.py   # Web scraping logic
│
├── gui/
│   ├── __init__.py
│   └── app.py                 # Tkinter GUI application
│
├── sample_data/
│   ├── messy_files/           # Sample files for testing
│   └── emails.txt            # Sample text with emails
│
├── output/
│   ├── organized_files/       # Output for file organizer
│   ├── extracted_emails.txt   # Output for email extractor
│   └── web_titles.txt         # Output for web scraper
│
├── main.py                    # CLI entry point
├── requirements.txt           # Python dependencies
├── README.md                  # Project documentation
└── .gitignore                # Git ignore rules
```

## Installation

1. **Clone or download the repository**

2. **Ensure Python 3.9+ is installed**
   ```bash
   python --version
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## How to Run

### Command Line Interface (CLI)

Run the main script:
```bash
python main.py
```

You will see a menu with the following options:
1. File Organizer
2. Email Extractor
3. Web Title Scraper
4. Launch GUI
5. Exit

Follow the prompts to use each automation tool.

### Graphical User Interface (GUI)

**Option 1: Launch from CLI**
```bash
python main.py
```
Then select option 4.

**Option 2: Launch directly**
```bash
python gui/app.py
```

**Option 3: Launch from main.py menu**
The GUI provides a clean interface with buttons for each automation tool. Click a button, select files or directories as prompted, and view the results in the status area.

## Example Use Cases

### File Organizer
- Organize a messy Downloads folder by file type
- Sort project files by extension
- Clean up a directory with mixed file types

**Example:**
```
Source: C:\Users\Downloads
Destination: (default - creates organized_files subfolder)
Result: Files organized into folders like pdf/, jpg/, txt/, etc.
```

### Email Extractor
- Extract email addresses from log files
- Parse emails from exported contact lists
- Find unique emails in documentation

**Example:**
```
Input: sample_data/emails.txt
Output: output/extracted_emails.txt
Result: Sorted list of unique email addresses
```

### Web Title Scraper
- Track page titles over time
- Build a catalog of web resources
- Monitor website changes

**Example:**
```
URL: https://www.example.com
Output: output/web_titles.txt
Result: Timestamped title saved to file
```

## Technologies Used

- **Python 3.9+**: Core programming language
- **Tkinter**: GUI framework (standard library)
- **requests**: HTTP library for web scraping
- **BeautifulSoup4**: HTML parsing library
- **Standard Library**: os, shutil, re, datetime, pathlib

## Code Quality Standards

- PEP 8 compliant code style
- Modular function design
- Comprehensive docstrings
- Meaningful variable names
- No hard-coded paths
- User-friendly error messages
- Type hints for function parameters

## Future Improvements

- Batch processing for multiple files/directories
- Configuration file support for default paths
- Progress bars for long-running operations
- Logging system for operation history
- Additional automation modules (image resizer, PDF merger, etc.)
- Export results in multiple formats (CSV, JSON)
- Undo functionality for file operations
- Multi-threading for concurrent operations

## License

This project is open source and available for portfolio and educational purposes.

## Contributing

This is a portfolio project demonstrating clean architecture and automation capabilities. Contributions and suggestions are welcome.

