from playwright.sync_api import sync_playwright
from config import BASE_URL

def scrape_dynamic():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL)
        html = page.content()
        browser.close()
    return html