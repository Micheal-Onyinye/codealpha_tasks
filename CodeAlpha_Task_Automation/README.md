
# Email Extraction Script 

## Description
This script extracts all valid email addresses from a text file and saves them into a new file.  
It uses regular expressions to identify email patterns within the text.

The script also includes error handling to manage missing files or unexpected issues.

## How It Works
- Reads the content of an input text file
- Uses a regular expression to find email addresses
- Writes all extracted emails into an output file
- Displays helpful messages about the extraction process

## Features
- Extracts multiple emails from a single file
- Supports common email formats
- Creates an output file even when no emails are found
- Handles file-related errors gracefully

## Requirements
- Python 3
- Standard Python libraries:
  - `re`
  - `os`

## How to Run
1. Save the file as `Extract_emails.py`
2. Open a terminal or command prompt
3. Run the script:

   ```bash
   python Extract_emails.py




# JPG File Mover 

## Description
This script moves all `.jpg` image files from a source directory to a destination directory.  
If the destination directory does not exist, it is created automatically.

Dummy files are generated to demonstrate how the script works.

## How It Works
- Checks if the destination folder exists and creates it if necessary
- Scans the source folder for `.jpg` files
- Moves each `.jpg` file to the destination folder
- Skips non-JPG files
- Displays messages for each action performed

## Features
- Automatically creates directories when needed
- Moves only `.jpg` files
- Ignores other file types
- Provides clear terminal feedback
- Handles missing files safely

## Requirements
- Python 3
- Standard Python libraries:
  - `os`
  - `shutil`

## How to Run
1. Save the file as `Move_jpgs.py`
2. Open a terminal or command prompt
3. Run the script:

   ```bash
   python Move_jpgs.py


# Webpage Title Scraper

## Description
This script fetches a webpage and extracts the content of its HTML `<title>` tag.  
The extracted title is then saved into a text file.

It is designed to handle common web-related errors such as timeouts and invalid URLs, making it safe and reliable for basic web scraping tasks.

## How It Works
- Sends an HTTP GET request to the provided URL
- Reads the HTML content of the webpage
- Uses a regular expression to locate the `<title>` tag
- Saves the extracted title into an output file
- Writes meaningful error messages if something goes wrong

## Features
- Scrapes webpage titles using HTTP requests
- Saves results to a file
- Handles timeouts and request errors gracefully
- Works with simple and static webpages
- Provides clear terminal feedback

## Requirements
- Python 3
- External library:
  - `requests`
- Standard Python libraries:
  - `re`
  - `os`

## Installation
If `requests` is not already installed, install it using:

  ```bash
  pip install requests

## How To Run
1. Save the file as `Scrape_tite.py`
2. Open a terminal or command prompt
3. Run the script:

  ```bash
  python Scrape_title.py



