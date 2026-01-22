import requests
import re
import os

def scrape_webpage_title(url, output_file):
    """
    Scrapes the title of a webpage and saves it to a file.
    """
    try:
        print(f"Attempting to scrape URL: {url}")
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise an exception for bad status codes

        # Simple regex to find the title tag content
        title_match = re.search(r"<title>(.*?)</title>", response.text, re.IGNORECASE | re.DOTALL)
        
        if title_match:
            title = title_match.group(1).strip()
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(title)
            print(f"Successfully scraped title from '{url}' and saved to '{output_file}'")
            print(f"Title: '{title}'")
        else:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write("No title found.")
            print(f"Could not find a <title> tag on '{url}'. Saved 'No title found.' to '{output_file}'.")

    except requests.exceptions.Timeout:
        print(f"Error: Request to '{url}' timed out after 10 seconds.")
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("Error: Request timed out.")
    except requests.exceptions.RequestException as e:
        print(f"Error scraping webpage '{url}': {e}")
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(f"Error: {e}")


if __name__ == "__main__":
    print("--- Running script: scrape_title.py ---")
    
    web_url = "http://example.com" # A simple, reliable page for demonstration
    title_output_file = "scraped_title.txt"

    scrape_webpage_title(web_url, title_output_file)
    print("\nScript finished.")
