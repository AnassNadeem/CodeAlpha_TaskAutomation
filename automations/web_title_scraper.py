"""
Web Title Scraper Module
Scrapes the title from a web page.
"""

import requests
from bs4 import BeautifulSoup
from datetime import datetime
from pathlib import Path
from typing import Tuple


def scrape_web_title(url: str, output_file: str = None) -> Tuple[bool, str, str]:
    """
    Scrape the title from a web page.
    
    Args:
        url: URL of the web page to scrape
        output_file: Optional path for output file. If None, uses output/web_titles.txt
    
    Returns:
        Tuple of (success: bool, message: str, title: str)
    """
    try:
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        title_tag = soup.find('title')
        
        if title_tag:
            title = title_tag.get_text().strip()
        else:
            title = "No title found"
        
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        if output_file is None:
            output_path = Path("output") / "web_titles.txt"
        else:
            output_path = Path(output_file)
        
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'a', encoding='utf-8') as f:
            f.write(f"[{timestamp}] {url}\n")
            f.write(f"Title: {title}\n")
            f.write("-" * 80 + "\n")
        
        message = f"Successfully scraped title from '{url}'. Saved to '{output_path}'."
        return True, message, title
        
    except requests.exceptions.RequestException as e:
        return False, f"Error: Failed to fetch URL. {str(e)}", ""
    except Exception as e:
        return False, f"Error: {str(e)}", ""

