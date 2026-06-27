import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

from domain.scrape_result import ScrapeResult
from domain.book import Book
from domain.exceptions import ScrapingError

class ScrapeService:
    
    def scrape(self, url):
        
        books_data = []
        
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
        
        except requests.RequestException:
            raise ScrapingError(
                'Website not available'
            )
        soup = BeautifulSoup(response.text, 'html.parser')
        
        next_link = soup.select_one("li.next a")
        if next_link:
            next_page = next_link.get("href")
            
        else:
            next_page = None    
        
        books = soup.select("article.product_pod")
        
        for book in books:
            title = book.h3.a['title']
    
            
            price = book.select_one(".price_color").text
            
            availability = book.select_one(".availability").text.strip()
            
            books_data.append(
                Book(
                title,
                price,
                availability
            ))
            
        return ScrapeResult(
            books=books_data,
            next_page=next_page
        )
    
    def scrape_all(self,url):
        
        all_books = []
        
        current_url = url
        
        while current_url:
            result = self.scrape(current_url)
            
            all_books.extend(result.books)
            
            current_url = (urljoin(current_url, result.next_page) if result.next_page else None)
            
        return all_books
        
    
        
        
        
service = ScrapeService()
# result = service.scrape_all('https://books.toscrape.com/')

# print(len(result))