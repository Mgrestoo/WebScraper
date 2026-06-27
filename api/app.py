from fastapi import FastAPI, HTTPException
from .models import ScrapeRequest, BookResponse, BooksResponse, ScrapeAllResponse
from services.scrape_service import service
from domain.exceptions import ScrapingError
from api.schemas import storage

app = FastAPI()


@app.post('/scrape',response_model=BooksResponse)
def scrape(request: ScrapeRequest):
    try:
        
        result = service.scrape(request.url)
        
        books = result.books
        
        
        response_books = [
            BookResponse(
                title=book.title,
                price=book.price,
                availability=book.availability
            )
            for book in books
        ]
        
        return BooksResponse(
        books=response_books,
        next_page=result.next_page
    )
    
    except ScrapingError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )    

@app.post(
    "/scrape-all",
    response_model=ScrapeAllResponse
)
def scrape_all(
    request: ScrapeRequest
):

    books = service.scrape_all(
        request.url
    )

    storage.save(books)

    return ScrapeAllResponse(
        success=True,
        books_scraped=len(books)
    )