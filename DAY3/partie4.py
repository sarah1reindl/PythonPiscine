import requests
from bs4 import BeautifulSoup

def get_one_book() -> dict:
    url = "http://books.toscrape.com/"
    response = requests.get(url)
    if response.status_code != 200:
        return {}
    soup = BeautifulSoup(response.text, "html.parser")
    first_book = soup.find("article", class_="product_pod")
    title = first_book.h3.a["title"]
    rating_tag = first_book.find("p")
    rating_class = rating_tag["class"][1]
    if rating_class == "One":
        rating = 1
    if rating_class == "Two":
        rating = 2
    if rating_class == "Three":
        rating = 3
    if rating_class == "Four":
        rating = 4
    if rating_class == "Five":
        rating = 5
    else:
        rating = 0
    price_text = first_book.find("p", class_="price_color").text
    price_text = price_text.replace("£", "").replace("Â", "").strip()
    price = float(price_text)
    return {"title": title, "rating": rating, "price": price}
book = get_one_book()
print(book)







import requests
from bs4 import BeautifulSoup

def get_one_book_complete() -> dict:
    url = "http://books.toscrape.com/"
    response = requests.get(url)
    if response.status_code != 200:
        return {}
    soup = BeautifulSoup(response.text, "html.parser")
    first_book = soup.find("article", class_="product_pod")
    title = first_book.h3.a["title"]
    rating_tag = first_book.find("p")
    rating_class = rating_tag["class"][1]
    if rating_class == "One":
        rating = 1
    if rating_class == "Two":
        rating = 2
    if rating_class == "Three":
        rating = 3
    if rating_class == "Four":
        rating = 4
    if rating_class == "Five":
        rating = 5
    else:
        rating = 0
    price_text = first_book.find("p", class_="price_color").text
    price_text = price_text.replace("£", "").replace("Â", "").strip()
    price = float(price_text)
    link = first_book.h3.a["href"]
    book_url = url + link
    r2 = requests.get(book_url)
    if r2.status_code != 200:
        description = ""
    else:
        soup2 = BeautifulSoup(r2.text, "html.parser")
        desc_tag = soup2.find("meta", attrs={"name": "description"})
        if desc_tag:
            description = desc_tag["content"].strip()
        else:
            description = ""

    return {"title": title, "rating": rating, "price": price, "description": description}
book_complete = get_one_book_complete()
print(book_complete)









