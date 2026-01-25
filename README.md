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
├── test_data/
│   ├── messy_files/           # Test files (3 JPG, 2 PDF, 1 TXT)
│   └── email_files/           # Test email file with 11 unique emails
│
├── output/                    # Output directory (auto-created)
│   ├── organized_files/       # Output for file organizer
│   ├── extracted_emails.txt   # Output for email extractor
│   └── web_titles.txt         # Output for web scraper
│
├── main.py                    # CLI entry point
├── test_all_features.py       # Comprehensive test suite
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

## Testing and Verification

### Quick Test Script

Run the comprehensive test suite to verify all features:

```bash
python test_all_features.py
```

This will test all 5 menu options with both default and custom paths.

### Manual Testing Guide

#### Test Data

The project includes test data in the `test_data/` directory:
- **File Organizer**: `test_data/messy_files/` (contains 3 JPG, 2 PDF, 1 TXT files)
- **Email Extractor**: `test_data/email_files/test_emails.txt` (contains 11 unique emails)
- **Web Scraper**: Use any valid URL (e.g., `https://www.example.com`)

#### Testing Option 1: File Organizer

1. Run `python main.py`
2. Select option **1**
3. Enter source directory: `test_data/messy_files`
4. For destination, press **Enter** for default (creates `test_data/messy_files/organized_files/`)
   - Or enter custom path: `output/my_organized_files`
5. **Verify**:
   - Check that 3 JPG files moved to `jpg/` folder
   - Check that 2 PDF files moved to `pdf/` folder
   - Check that 1 TXT file moved to `txt/` folder
   - Original files should be removed from source directory

**Expected Output:**
```
Successfully organized 6 file(s) into 3 folder(s).
```

#### Testing Option 2: Email Extractor

1. Run `python main.py`
2. Select option **2**
3. Enter input file: `test_data/email_files/test_emails.txt`
4. For output file, press **Enter** for default (creates `test_data/email_files/extracted_emails.txt`)
   - Or enter custom path: `output/my_emails.txt`
5. **Verify**:
   - Output file contains 11 unique emails
   - Emails are sorted alphabetically
   - Duplicates are removed
   - File should contain: `ceo@company.com`, `contact@example.org`, `cto@company.com`, etc.

**Expected Output:**
```
Successfully extracted 11 unique email address(es). Saved to 'test_data\email_files\extracted_emails.txt'.
```

#### Testing Option 3: Web Title Scraper

1. Run `python main.py`
2. Select option **3**
3. Enter URL: `https://www.example.com`
4. For output file, press **Enter** for default (creates `output/web_titles.txt`)
   - Or enter custom path: `output/my_titles.txt`
5. **Verify**:
   - Output file contains timestamp
   - URL is recorded
   - Title is extracted (e.g., "Example Domain")
   - Multiple runs append to the same file

**Expected Output:**
```
Successfully scraped title from 'https://www.example.com'. Saved to 'output\web_titles.txt'.
Title: Example Domain
```

#### Testing Option 4: Launch GUI

1. Run `python main.py`
2. Select option **4**
3. **Verify**:
   - GUI window opens
   - Three buttons are visible: File Organizer, Email Extractor, Web Title Scraper
   - Status area at bottom shows "Ready"
   - Click each button and verify file dialogs work
   - Test each automation through the GUI

#### Testing Option 5: Exit

1. Run `python main.py`
2. Select option **5**
3. **Verify**: Program exits cleanly

### Default Path Behavior

When you press **Enter** for default paths:

- **File Organizer**: Creates `source_directory/organized_files/` folder
- **Email Extractor**: Creates `input_file_directory/extracted_emails.txt`
- **Web Scraper**: Creates `output/web_titles.txt` (directory created automatically)

All default directories are created automatically if they don't exist.

## Example Use Cases

### File Organizer
- Organize a messy Downloads folder by file type
- Sort project files by extension
- Clean up a directory with mixed file types

**Example:**
```
Source: test_data/messy_files
Destination: (press Enter for default)
Result: Files organized into test_data/messy_files/organized_files/
  - jpg/ folder with 3 JPG files
  - pdf/ folder with 2 PDF files
  - txt/ folder with 1 TXT file
```

### Email Extractor
- Extract email addresses from log files
- Parse emails from exported contact lists
- Find unique emails in documentation

**Example:**
```
Input: test_data/email_files/test_emails.txt
Output: (press Enter for default)
Result: test_data/email_files/extracted_emails.txt with 11 unique sorted emails
```

### Web Title Scraper
- Track page titles over time
- Build a catalog of web resources
- Monitor website changes

**Example:**
```
URL: https://www.example.com
Output: (press Enter for default)
Result: output/web_titles.txt with timestamped title entries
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

## Verification Checklist

After running tests, verify:

✅ **File Organizer**:
- JPG files moved to `jpg/` folder
- PDF files moved to `pdf/` folder  
- TXT files moved to `txt/` folder
- Original files removed from source directory
- Default path works (creates `source_dir/organized_files/`)

✅ **Email Extractor**:
- Output file created with unique emails
- Duplicates removed
- Emails sorted alphabetically
- Default path works (creates `input_dir/extracted_emails.txt`)

✅ **Web Title Scraper**:
- Output file created with timestamp
- URL and title recorded
- Multiple runs append to file
- Default path works (creates `output/web_titles.txt`)

✅ **GUI**:
- Window opens successfully
- All three buttons functional
- File dialogs work correctly
- Status messages display properly

✅ **Exit**:
- Program exits cleanly without errors

## Contributing

This is a portfolio project demonstrating clean architecture and automation capabilities. Contributions and suggestions are welcome.

