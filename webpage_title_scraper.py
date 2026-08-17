import requests
import re
import os

def scrape_webpage_title(url: str, output_file: str):
    """
    Scrapes the <title> tag of a specified webpage using 'requests' and 're',
    and saves the title to a text file.
    """
    print(f"Fetching webpage content from: {url}")
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        # Regex to extract text inside <title>...</title> tags
        title_match = re.search(r'<title>(.*?)</title>', response.text, re.IGNORECASE | re.DOTALL)
        
        if title_match:
            title = title_match.group(1).strip()
            print(f"Scraped Webpage Title: '{title}'")
            
            # Ensure directory for output file exists
            output_dir = os.path.dirname(output_file)
            if output_dir and not os.path.exists(output_dir):
                os.makedirs(output_dir)
                
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(f"URL: {url}\nTitle: {title}\n")
            
            print(f"Successfully saved title to '{output_file}'")
        else:
            print("No <title> tag found on the webpage.")

    except requests.RequestException as e:
        print(f"Error fetching URL '{url}': {e}")

if __name__ == "__main__":
    target_url = "https://example.com"
    out_file = os.path.join(os.path.dirname(__file__), "sample_data", "webpage_title.txt")

    print("--- Option 3: Webpage Title Scraper ---")
    scrape_webpage_title(target_url, out_file)
