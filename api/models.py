from pydantic import BaseModel

class ScrapeRequest(BaseModel):
    url: str
 

class ScrapeResponse(BaseModel):
    title: str
    headings: list[str]
    links: list[str]    
    

class BookResponse(BaseModel):
    title: str
    price: str
    availability: str
   
class BooksResponse(BaseModel):
    books: list[BookResponse]  
    next_page: str | None
    
class ScrapeAllResponse(BaseModel):
    success: bool
    books_scraped: int    
        