# My Scraper Project

## Overview
This project is a **web scraper and ETL system** that extracts product data from websites.  
It handles **static and dynamic sites**, cleans data, and exports it to **CSV and Excel**.

## Features
- Scrape **static sites** using Requests + BeautifulSoup + lxml
- Scrape **dynamic sites** using Playwright
- Extract **product names, links, and page titles**
- Clean and structure data
- Export to **CSV and Excel**
- Ready for **freelance or portfolio projects**

## Folder Structure
my_scraper_project/ ├─ main.py ├─ config.py ├─ scrapers/ ├─ parsers/ ├─ utils/ ├─ data/ └─ logs/
Copy code

## Installation
```bash
pip install -r requirements.txt
playwright install
Usage
Bash
Copy code
python main.py
The scraper will fetch the data, clean it, and save:
data/products.csv
data/products.xlsx
Tools & Libraries
Python 3
Requests
BeautifulSoup
lxml
Pandas
Playwright
Openpyxl
Notes
Update config.py to change target URLs, headers, or delays
Works for both static and JavaScript-heavy websites