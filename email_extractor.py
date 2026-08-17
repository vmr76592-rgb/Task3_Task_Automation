import re
import os

def extract_emails(input_file: str, output_file: str):
    """
    Extracts all email addresses from a text file using Regular Expressions (re)
    and saves them into an output file.
    """
    if not os.path.exists(input_file):
        print(f"Error: Input file '{input_file}' not found.")
        return

    # Regular expression pattern for matching email addresses
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find all email matches
    emails = re.findall(email_pattern, content)
    # Remove duplicates while preserving order
    unique_emails = list(dict.fromkeys(emails))

    # Ensure directory for output file exists
    output_dir = os.path.dirname(output_file)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Save extracted emails to output file
    with open(output_file, 'w', encoding='utf-8') as f:
        for email in unique_emails:
            f.write(email + '\n')

    print(f"Extraction Complete!")
    print(f"Found {len(unique_emails)} unique email address(es). Saved to '{output_file}':")
    for email in unique_emails:
        print(f" - {email}")

if __name__ == "__main__":
    base_dir = os.path.dirname(__file__)
    inp = os.path.join(base_dir, "sample_data", "sample_emails.txt")
    out = os.path.join(base_dir, "sample_data", "extracted_emails.txt")

    print("--- Option 2: Extract Email Addresses ---")
    extract_emails(inp, out)
