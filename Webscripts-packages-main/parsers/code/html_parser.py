from bs4 import BeautifulSoup

def extract_products(html):
    soup = BeautifulSoup(html, "lxml")
    products = soup.find_all("article")
    data = []
    for product in products:
        name = product.find("h3").text
        link = product.find("a")["href"]
        data.append({"Product Name": name, "Product Link": link})
    return data