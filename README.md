# Cloudflare Bypass Scraper (Ministry of Development)

This project uses **SeleniumBase UC (Undetected Mode)** to scrape news data from the Ministry of Development website while bypassing Cloudflare protection.

## 🛠 Setup Instructions

### 1. Create a Virtual Environment
It is recommended to use a virtual environment to keep your global Python installation clean.

Ensure you are in the folder with scraper.py and requirements.txt

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```
### 2. Install Requirements
Once the virtual environment is active, install the necessary library:

```bash
pip install -r requirements.txt
```
### 3. Run the Scraper
Run the script using Python:

```bash
python scraper.py
```

## Output Details

**File Name:** ministry_news.json

**Location:** The file will be created in the same folder as the scraper.py script.

**Format:** A JSON array containing the date, title, content, and url for each news item.