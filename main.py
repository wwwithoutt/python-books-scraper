import requests 
from bs4 import BeautifulSoup
import pandas as pd 

# url = "https://books.toscrape.com/catalogue/category/books/travel_2/index.html"
# travel_books = []
# req = requests.get(url)
# req.encoding = "utf-8"

# soup = BeautifulSoup(req.text, "html.parser")
# books = soup.find_all("article" , class_="product_pod")

# for book in books : 
#     title = book.h3.a["title"]
#     price = book.find("p", class_="price_color")
#     rating = book.p["class"][-1]
    

#     travel_books.append({
#         "Title" : title,
#         "Price" : price.text,
#         "Rating" : rating
#     })

# df = pd.DataFrame(travel_books)

# df.to_excel("travel_books.xlsx", index=False)
# print("Saved")

url = "https://books.toscrape.com/catalogue/category/books/mystery_3/index.html"
req = requests.get(url)
req.encoding = "utf-8" 
soup = BeautifulSoup(req.text, "html.parser")
print(f"----------------------------------\nTitle :{soup.title.text}\n----------------------------------")

book = soup.find_all("article", class_= "product_pod")
print(book)
