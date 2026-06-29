from fastapi import FastAPI

app = FastAPI(
    docs_url="/",  # Thay đổi đường dẫn truy cập Swagger UI (mặc định là /docs)
)
books = [
{
"id": 1,
"title": "Python Basic",
"author": "Lê Minh Thu",
"category": "programming",
"year": 2022,
"is_available": True
},
{
"id": 2,
"title": "Web API Design",
"author": "Phạm Lan Hồng",
"category": "web",
"year": 2021,
"is_available": True
},
{
"id": 3,
"title": "Database System",
"author": "Lê Minh Huyền",
"category": "database",
"year": 2020,
"is_available": False
},
{
"id": 4,
"title": "Clean Code",
"author": "Lê Ánh Linh",
"category": "programming",
"year": 2008,
"is_available": False
},
{
"id": 5,
"title": "Computer Network",
"author": "Vũ Hồng Vân",
"category": "network",
"year": 2019,
"is_available": True
}
]
@app.get("/")

def root():
    return {"message": "Hello World"}

@app.get("/health")
def get_health():
    return {"message": "Library API is running"}
@app.get("/books")
def get_books():
    return books

@app.get("/books/available")
def get_avai_books():
    avai_books = []
    for book in books:
        if book.get("is_available") == True:
            avai_books.append(book)
    return avai_books
@app.get("/books/borrowed")
def get_borr_books():
    borr_books = []
    for book in books:
        if book.get("is_available") == False:
            borr_books.append(book)
    return borr_books
def main():
    import uvicorn
    uvicorn.run("main:app",port=4000,reload=True)

if __name__ == '__main__':
    main()