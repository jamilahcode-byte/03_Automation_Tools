import requests
from bs4 import BeautifulSoup
from config import BASE_URL, HEADERS, DELAY
import time

def scrape_static():
    response = requests.get(BASE_URL, headers=HEADERS)
    soup = BeautifulSoup(response.text, "lxml")
    products = soup.find_all("article")
    data = []

    for product in products:
        name = product.find("h3").text
        link = product.find("a")["href"]
        data.append({"Product Name": name, "Product Link": link})
        time.sleep(DELAY)
    
    return data