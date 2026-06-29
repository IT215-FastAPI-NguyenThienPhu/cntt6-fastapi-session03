from fastapi import FastAPI
app = FastAPI()
books = [
    {"id": 1, "title": "Clean Code", "author": "Robert C. Martin", "category": "programming", "year": 2008, "is_available": True},
    {"id": 2, "title": "Design Patterns", "author": "Gang of Four", "category": "programming", "year": 1994, "is_available": False},
    {"id": 3, "title": "Database Systems", "author": "Hector Garcia-Molina", "category": "database", "year": 2008, "is_available": True},
    {"id": 4, "title": "Computer Networks", "author": "Andrew S. Tanenbaum", "category": "network", "year": 2010, "is_available": False},
    {"id": 5, "title": "JavaScript: The Good Parts", "author": "Douglas Crockford", "category": "web", "year": 2008, "is_available": True},
    {"id": 6, "title": "FastAPI Basic", "author": "Nguyen Van A", "category": "web", "year": 2023, "is_available": True}
]

@app.get("/books/statistics")
def get_books_statistics():
    total_books = len(books)
    available_books = sum(1 for book in books if book.get("is_available") is True)
    borrowed_books = total_books - available_books
    return {
        "total_books": total_books,
        "available_books": available_books,
        "borrowed_books": borrowed_books
    }

@app.get("/books/categories")
def get_books_categories():
    categories = list(set(book.get("category") for book in books))
    return {
        "categories": categories
    }

@app.get("/books/latest")
def get_latest_book():
    if not books:
        return {"message": "No books available"}
    latest_book = max(books, key=lambda x: x.get("year", 0))
    return latest_book