from scrapers.requests_scraper import scrape_static
from scrapers.playwright_scraper import scrape_dynamic
from parsers.html_parser import extract_products
from utils.file_utils import save_data
from config import CSV_PATH, EXCEL_PATH
from utils.clean_utils import clean_data


# Clean scraped data
cleaned_data = clean_data(all_data)


# 1️⃣ Scrape static site
static_data = scrape_static()

# 2️⃣ Scrape dynamic site
dynamic_html = scrape_dynamic()
dynamic_data = extract_products(dynamic_html)

# Combine data
all_data = static_data + dynamic_data

# 3️⃣ Save output
save_data(all_data, CSV_PATH, EXCEL_PATH)

print("Scraping complete. Data saved to CSV and Excel.")