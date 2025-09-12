from bs4 import BeautifulSoup

def create_bs_obj(file: str):
    file = open(file, "r", encoding="utf-8")
    content = file.read()
    file.close()
    soup = BeautifulSoup(content, "html.parser")
    return soup

soup = create_bs_obj("example.html")
print(soup)








from bs4 import BeautifulSoup

def find_title(file: str) -> str:
    file = open(file, "r", encoding="utf-8")
    content = file.read()
    file.close()
    soup = BeautifulSoup(content, "html.parser")
    return str(soup.title.string)
file = "example.html"
title = find_title(file)
print(title)







from bs4 import BeautifulSoup

def find_paragraphs(file: str) -> list[str]:
    file = open(file, "r", encoding="utf-8")
    content = file.read()
    file.close()
    soup = BeautifulSoup(content, "html.parser")

    paragraphs = soup.find_all("p")
    result = []
    for p in paragraphs:
        result.append(str(p))
    return result

file = "example.html"
paragraphs = find_paragraphs(file)
for paragraph in paragraphs:
    print(paragraph)







from bs4 import BeautifulSoup

def find_links(file: str) -> list[str]:
    f = open(file, "r", encoding="utf-8")
    content = f.read()
    f.close()
    soup = BeautifulSoup(content, "html.parser")

    links = soup.find_all("a")
    result = []
    for a in links:
        if "href" in a.attrs:
            result.append(a["href"])
    return result
file = "example.html"
links = find_links(file)
print(links)








from bs4 import BeautifulSoup

def find_elements_with_css_class(file: str, class_name: str) -> list[str]:
    file = open(file, "r", encoding="utf-8")
    content = file.read()
    file.close()
    soup = BeautifulSoup(content, "html.parser")
    elems = soup.find_all(class_=class_name)
    result = []
    for e in elems:
        result.append(str(e))
    return result
file = "example.html"
css_classes = find_elements_with_css_class(file, "info")
for class_elem in css_classes:
    print(class_elem)







from bs4 import BeautifulSoup
import re

def find_headers(file: str) -> list[str]:
    file = open(file, "r", encoding="utf-8")
    content = file.read()
    file.close()
    soup = BeautifulSoup(content, "html.parser")
    headers = soup.find_all(re.compile("h[1-6]"))
    result = []
    for h in headers:
        result.append(h.get_text())
    return result
file = "example.html"
headers = find_headers(file)
print(headers)








