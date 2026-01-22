"""
Email Extractor Module
Extracts email addresses from text files using regex.
"""

import re
from pathlib import Path
from typing import Tuple, List


def extract_emails(input_file: str, output_file: str = None) -> Tuple[bool, str, int]:
    """
    Extract email addresses from a text file.
    
    Args:
        input_file: Path to the text file containing emails
        output_file: Optional path for output file. If None, uses input_file directory/extracted_emails.txt
    
    Returns:
        Tuple of (success: bool, message: str, count: int)
    """
    try:
        input_path = Path(input_file)
        
        if not input_path.exists():
            return False, f"Error: Input file '{input_file}' does not exist.", 0
        
        if not input_path.is_file():
            return False, f"Error: '{input_file}' is not a file.", 0
        
        with open(input_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'
        emails = re.findall(email_pattern, content)
        
        if not emails:
            return True, "No email addresses found in the file.", 0
        
        unique_emails = sorted(set(emails), key=str.lower)
        count = len(unique_emails)
        
        if output_file is None:
            output_path = input_path.parent / "extracted_emails.txt"
        else:
            output_path = Path(output_file)
        
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            for email in unique_emails:
                f.write(email + '\n')
        
        message = f"Successfully extracted {count} unique email address(es). Saved to '{output_path}'."
        return True, message, count
        
    except PermissionError:
        return False, f"Error: Permission denied. Check if you have access to '{input_file}'.", 0
    except UnicodeDecodeError:
        return False, f"Error: Unable to read file. It may not be a text file.", 0
    except Exception as e:
        return False, f"Error: {str(e)}", 0

