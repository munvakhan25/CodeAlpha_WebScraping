import requests
from bs4 import BeautifulSoup
import pandas as pd
url = "https://quotes.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")
quotes_data = []
quotes = soup.find_all("div", class_="quote")
for q in quotes:
    text = q.find("span", class_="text").get_text()
    author = q.find("small", class_="author").get_text()
    tags = [tag.get_text() for tag in q.find_all("a", class_="tag")]
    
    quotes_data.append({
        "Quote": text,
        "Author": author,
        "Tags": ", ".join(tags)
    })
df = pd.DataFrame(quotes_data)
df.to_csv("quotes.csv", index=False)
print("Scraping Completed! File saved as quotes.csv")
df.head()