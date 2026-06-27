from infrastructure.CsvStorage import CSVStorage
from services.scrape_service import service

storage = CSVStorage("books.csv")

# books = service.scrape_all(
#     "https://books.toscrape.com/"
# )

# storage.save(books)

# print(
#     f"Saved {len(books)} books"
# )