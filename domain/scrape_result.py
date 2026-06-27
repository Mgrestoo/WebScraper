from dataclasses import dataclass
from .book import Book

@dataclass 
class ScrapeResult:
    books: list[Book]
    next_page: str | None
        
    
        