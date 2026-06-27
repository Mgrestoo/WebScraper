import csv

class CSVStorage:
    def __init__(self,filename):
        self.filename = filename
        
    def save(self,books):
        with open(self.filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(
                ["title", "price","availability"]
            )    
            
            for book in books:
                writer.writerow(
                    [book.title,
                     book.price,
                     book.availability
                    ]
                )
    