# Task 3: Task Automation with Python Scripts

## 📌 Project Overview
This project provides Python scripts to automate repetitive real-life tasks as specified in **Task 3**.

It includes complete implementations for all 3 task options:
1. **Move all `.jpg` files from a folder to a new folder** (using `os` and `shutil`).
2. **Extract all email addresses from a `.txt` file and save them to another file** (using `re` and file handling).
3. **Scrape the title of a webpage and save it** (using `requests` and `re`).

---

## 🛠️ Key Concepts Used
- **`os`**: Navigating file paths, creating directories, and listing directory contents.
- **`shutil`**: Moving files across directories safely.
- **`re`**: Regular expressions for searching and extracting pattern-based data (emails, HTML tags).
- **`requests`**: Performing HTTP GET requests to fetch web page content.
- **`file handling`**: Reading and writing text files using context managers (`with open(...)`).

---

## 📁 Directory Structure
```
Task3_Task_Automation/
├── main_automation.py       # Interactive menu runner for all automation tasks
├── move_jpg_files.py        # Task Idea 1: Image organizer script
├── email_extractor.py       # Task Idea 2: Regex email extractor script
├── webpage_title_scraper.py # Task Idea 3: Web scraper script
├── requirements.txt         # Dependencies (requests)
└── README.md                # Project documentation
```

---

## 🚀 Quick Start Guide

### 1. Install Dependencies
Make sure Python 3.x is installed, then install required library:
```bash
pip install -r requirements.txt
```

### 2. Run the Main Automation Suite
Run `main_automation.py` to launch the interactive menu or execute all tasks at once:
```bash
python main_automation.py
```

### 3. Run Individual Tasks
You can also run each task script individually:

- **Move `.jpg` files:**
  ```bash
  python move_jpg_files.py
  ```

- **Extract Emails:**
  ```bash
  python email_extractor.py
  ```

- **Scrape Webpage Title:**
  ```bash
  python webpage_title_scraper.py
  ```

---

## 📝 Script Explanations

### Idea 1: File Organizer (`move_jpg_files.py`)
- Scans a source folder for `.jpg` / `.jpeg` files.
- Creates the target directory if it does not already exist.
- Uses `shutil.move()` to safely move all matching images.

### Idea 2: Email Extractor (`email_extractor.py`)
- Uses the regex pattern `r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'`.
- Reads a `.txt` file line-by-line or in bulk, extracts emails, deduplicates them, and saves them line-by-line in an output `.txt` file.

### Idea 3: Webpage Title Scraper (`webpage_title_scraper.py`)
- Sends an HTTP request to a website using `requests.get()`.
- Parses the HTML source code using regular expressions to extract text inside `<title>...</title>`.
- Saves the target URL and title text to `webpage_title.txt`.
