import requests
from bs4 import BeautifulSoup
import pandas as pd

books = []

base_url = "https://books.toscrape.com/catalogue/page-{}.html"

for page in range(1, 51):

    print(f"Scraping Page {page}...")

    url = base_url.format(page)

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    for book in soup.find_all("article", class_="product_pod"):

        title = book.h3.a["title"]

        price = book.find("p", class_="price_color").text

        availability = book.find("p", class_="instock availability").text.strip()

        rating = book.p["class"][1]

        books.append([title, price, rating, availability])

df = pd.DataFrame(
    books,
    columns=["Book Name", "Price", "Rating", "Availability"]
)

df.to_csv("books.csv", index=False, encoding="utf-8-sig")

print("\nTotal Books:", len(df))
print("Data saved successfully into books.csv")