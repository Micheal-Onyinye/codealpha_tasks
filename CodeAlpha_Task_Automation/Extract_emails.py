import re
import os

def extract_emails(input_file, output_file):
    """
    Extracts all email addresses from a text file and saves them to another file.
    """
    # Relaxed email regex to catch most common formats
    email_regex = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    
    try:
        with open(input_file, 'r', encoding='utf-8') as f_in:
            content = f_in.read()
        
        emails = re.findall(email_regex, content)
        
        with open(output_file, 'w', encoding='utf-8') as f_out:
            if emails:
                for email in emails:
                    f_out.write(email + "\n")
                print(f"Extracted {len(emails)} email(s) from '{input_file}' and saved to '{output_file}'")
            else:
                f_out.write("No email addresses found.\n")
                print(f"No email addresses found in '{input_file}'. An empty (or 'no emails found') file '{output_file}' was created.")
        
    except FileNotFoundError:
        print(f"Error: The input file '{input_file}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    print("--- Running script: extract_emails.py ---")
    
    emails_input_file = "emails.txt"
    emails_output_file = "extracted_emails.txt"

    # Create a dummy emails.txt file for demonstration
    with open(emails_input_file, "w", encoding='utf-8') as f:
        f.write("Here are some emails to extract:\n")
        f.write("Contact us at support@example.com for help.\n")
        f.write("Or reach out to the sales team: sales.team@company.co.uk.\n")
        f.write("Invalid email formats: user@.com, @domain.com, user@domain\n")
        f.write("Another valid one is john.doe123@sub.domain.org.\n")
        f.write("No emails in this line.\n")
        f.write("Test with multiple on one line: info@test.net and contact@web.info\n")

    print(f"Created dummy file '{emails_input_file}' for demonstration.")

    extract_emails(emails_input_file, emails_output_file)
    print("\nScript finished.")
