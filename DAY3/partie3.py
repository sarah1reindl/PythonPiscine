import requests
from bs4 import BeautifulSoup

def find_links_in_paragraphs(url: str) -> list[str]:
    r = requests.get(url)
    if r.status_code != 200:
        raise Exception("Error")

    html = r.text
    soup = BeautifulSoup(html, "html.parser")
    links = []
    paragraphs = soup.find_all("p")
    for p in paragraphs:
        a_tags = p.find_all("a")
        for a in a_tags:
            href = a.get("href")
            if href:
                links.append(href)

    return links




