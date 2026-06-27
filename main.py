import requests
from bs4 import BeautifulSoup

# Fetch the website
url = 'http://books.toscrape.com/'
response = requests.get(url)

soup = BeautifulSoup(response.text, 'html.parser')

result = soup.select('article.product_pod')
print(len(result))
print(result[0])

