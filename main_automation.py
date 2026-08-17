import os
import sys
from move_jpg_files import move_jpg_files
from email_extractor import extract_emails
from webpage_title_scraper import scrape_webpage_title

def create_sample_environment(base_dir: str):
    """Creates sample files and directories for testing task automation scripts."""
    sample_dir = os.path.join(base_dir, "sample_data")
    unorganized_dir = os.path.join(sample_dir, "unorganized_files")
    
    os.makedirs(unorganized_dir, exist_ok=True)

    # 1. Create dummy image and text files for Option 1
    dummy_files = ["photo1.jpg", "vacation.JPG", "document.pdf", "image2.jpeg", "notes.txt"]
    for filename in dummy_files:
        file_path = os.path.join(unorganized_dir, filename)
        if not os.path.exists(file_path):
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(f"Dummy content for {filename}")

    # 2. Create sample text file with emails for Option 2
    sample_text_path = os.path.join(sample_dir, "sample_emails.txt")
    if not os.path.exists(sample_text_path):
        sample_content = """
        Hello Team,

        Please find the contact details below:
        - Primary Contact: alice.smith@example.com
        - Technical Support: support@company.org
        - Sales Inquiry: sales.department@business.co.in
        - Duplicate Entry: alice.smith@example.com
        - Invalid Format: user@domain@com or info#test.com

        Regards,
        Admin (admin_office@domain.net)
        """
        with open(sample_text_path, "w", encoding="utf-8") as f:
            f.write(sample_content)

    print("Sample environment initialized in 'sample_data/' directory.")

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    create_sample_environment(base_dir)

    print("\n==============================================")
    print("      TASK 3: TASK AUTOMATION SUITE          ")
    print("==============================================")
    print("1. Option 1: Move all .jpg files to a new folder")
    print("2. Option 2: Extract email addresses from text file")
    print("3. Option 3: Scrape webpage title and save it")
    print("4. Run ALL Automation Tasks")
    print("5. Exit")
    print("==============================================")

    choice = input("Enter your choice (1-5) [Default = 4]: ").strip()
    if not choice:
        choice = "4"

    if choice == "1":
        src = os.path.join(base_dir, "sample_data", "unorganized_files")
        dest = os.path.join(base_dir, "sample_data", "jpg_images")
        move_jpg_files(src, dest)

    elif choice == "2":
        inp = os.path.join(base_dir, "sample_data", "sample_emails.txt")
        out = os.path.join(base_dir, "sample_data", "extracted_emails.txt")
        extract_emails(inp, out)

    elif choice == "3":
        url = input("Enter URL to scrape [Default: https://example.com]: ").strip()
        if not url:
            url = "https://example.com"
        out = os.path.join(base_dir, "sample_data", "webpage_title.txt")
        scrape_webpage_title(url, out)

    elif choice == "4":
        print("\n--- [1/3] Running Image Organizer ---")
        src = os.path.join(base_dir, "sample_data", "unorganized_files")
        dest = os.path.join(base_dir, "sample_data", "jpg_images")
        move_jpg_files(src, dest)

        print("\n--- [2/3] Running Email Extractor ---")
        inp = os.path.join(base_dir, "sample_data", "sample_emails.txt")
        out = os.path.join(base_dir, "sample_data", "extracted_emails.txt")
        extract_emails(inp, out)

        print("\n--- [3/3] Running Webpage Title Scraper ---")
        url = "https://example.com"
        out_title = os.path.join(base_dir, "sample_data", "webpage_title.txt")
        scrape_webpage_title(url, out_title)

        print("\n==============================================")
        print("  ALL 3 TASK AUTOMATIONS EXECUTED SUCCESSFULLY! ")
        print("==============================================")

    elif choice == "5":
        print("Exiting.")
        sys.exit(0)
    else:
        print("Invalid option selected.")

if __name__ == "__main__":
    main()
