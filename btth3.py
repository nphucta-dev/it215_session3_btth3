from lib import *
from fastapi import FastAPI
import utils

app = FastAPI()


@app.get("/books/statistics")
def get_book_statistics():
    total_books = len(books)
    available_books = len(utils.get_return_book(books, is_available=True))
    borrowed_books = len(utils.get_return_book(books, is_available=False))
    
    return {
        "status": "success",
        "message": "Get statistics book successfully",
        "data": {
            "total_books": total_books,
            "available_books": available_books,
            "borrowed_books": borrowed_books
        }
    }

@app.get("/books/categories")
def get_book_categories():
    categories = [book["category"] for book in books]
    
    categories_filtered = list(set(categories))
    
    return {
        "status": "success",
        "message": "Get categories successfully",
        "data": categories_filtered
    }

@app.get("/books/latest")
def get_book_latest():
    # books.sort(key=lambda book: book["year"])
    
    latest_book = max(books, key=lambda book: book["year"])

    return {
        "status": "success",
        "message": "Get latest book successfully",
        "data": latest_book
    }