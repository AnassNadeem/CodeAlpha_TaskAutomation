"""
File Organizer Module
Organizes files by extension into separate folders.
"""

import os
import shutil
from pathlib import Path
from typing import Tuple


def organize_files(source_dir: str, destination_dir: str = None) -> Tuple[bool, str]:
    """
    Organize files in a directory by their extensions.
    
    Args:
        source_dir: Path to the directory containing files to organize
        destination_dir: Optional path for organized files. If None, uses source_dir/organized_files
    
    Returns:
        Tuple of (success: bool, message: str)
    """
    try:
        source_path = Path(source_dir)
        
        if not source_path.exists():
            return False, f"Error: Source directory '{source_dir}' does not exist."
        
        if not source_path.is_dir():
            return False, f"Error: '{source_dir}' is not a directory."
        
        if destination_dir is None:
            destination_path = source_path / "organized_files"
        else:
            destination_path = Path(destination_dir)
        
        destination_path.mkdir(parents=True, exist_ok=True)
        
        files_organized = 0
        extensions_found = set()
        
        for item in source_path.iterdir():
            if item.is_file():
                extension = item.suffix.lower()
                if not extension:
                    extension = "_no_extension"
                else:
                    extension = extension[1:]
                
                extensions_found.add(extension)
                extension_folder = destination_path / extension
                extension_folder.mkdir(exist_ok=True)
                
                destination_file = extension_folder / item.name
                
                if destination_file.exists():
                    base_name = item.stem
                    counter = 1
                    while destination_file.exists():
                        new_name = f"{base_name}_{counter}{item.suffix}"
                        destination_file = extension_folder / new_name
                        counter += 1
                
                shutil.move(str(item), str(destination_file))
                files_organized += 1
        
        if files_organized == 0:
            return True, "No files found to organize in the source directory."
        
        message = f"Successfully organized {files_organized} file(s) into {len(extensions_found)} folder(s)."
        return True, message
        
    except PermissionError:
        return False, f"Error: Permission denied. Check if you have access to '{source_dir}'."
    except Exception as e:
        return False, f"Error: {str(e)}"

