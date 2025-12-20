# from typing import Optional, List
# from pydantic import BaseModel, Field, validator

# class BookCreate(BaseModel):
#     title: str = Field(..., min_length=1, max_length=200)
#     author: str
#     pages: int = Field(gt=0, le=10000)
#     rating: Optional[float] = Field(None, ge=0, le=5)
    
#     @validator('rating')
#     def round_rating(cls, v):
#         return round(v, 1) if v else None

# # Practice: Add validators for ISBN, publication year, price



# from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
# from sqlalchemy.orm import sessionmaker

# # Async database session
# async def get_db() -> AsyncSession:
#     async with async_session() as session:
#         yield session

# # Async endpoint
# @app.get("/books/{book_id}")
# async def get_book(book_id: int, db: AsyncSession = Depends(get_db)):
#     result = await db.execute(select(Book).where(Book.id == book_id))
#     book = result.scalar_one_or_none()
#     return book

# # Practice Tasks:

# # Make all your endpoints async
# # Use asyncio.gather() for parallel operations
# # Implement async file operations
# # Add async caching with aioredi





# from fastapi import Depends, HTTPException, status

# # Pagination dependency
# class Pagination:
#     def __init__(self, skip: int = 0, limit: int = 100):
#         self.skip = skip
#         self.limit = min(limit, 100)  # Max 100 items

# # Authentication dependency
# async def get_current_user(token: str = Depends(oauth2_scheme)):
#     user = verify_token(token)
#     if not user:
#         raise HTTPException(status_code=401, detail="Invalid credentials")
#     return user

# # Usage
# @app.get("/books/")
# async def list_books(
#     pagination: Pagination = Depends(),
#     current_user: User = Depends(get_current_user)
# ):
#     # Now you have pagination and current_user
#     pass


# # Practice:

# # Create a permission checker dependency
# # Build a rate limiter dependency
# # Make a query filter dependency

# from fastapi import FastAPI, Request
# from fastapi.responses import JSONResponse

# class BookNotFoundError(Exception):
#     def __init__(self, book_id: int):
#         self.book_id = book_id

# @app.exception_handler(BookNotFoundError)
# async def book_not_found_handler(request: Request, exc: BookNotFoundError):
#     return JSONResponse(
#         status_code=404,
#         content={
#             "message": f"Book {exc.book_id} not found",
#             "error_code": "BOOK_NOT_FOUND"
#         }
#     )

# # In your endpoint
# @app.get("/books/{book_id}")
# async def get_book(book_id: int, db: Session = Depends(get_db)):
#     book = db.query(Book).filter(Book.id == book_id).first()
#     if not book:
#         raise BookNotFoundError(book_id)
#     return book





# from sqlalchemy.orm import relationship, joinedload

# class Author(Base):
#     __tablename__ = "authors"
#     id = Column(Integer, primary_key=True)
#     name = Column(String)
#     books = relationship("Book", back_populates="author")

# class Book(Base):
#     __tablename__ = "books"
#     id = Column(Integer, primary_key=True)
#     title = Column(String)
#     author_id = Column(Integer, ForeignKey("authors.id"))
#     author = relationship("Author", back_populates="books")
#     reviews = relationship("Review", back_populates="book")

# # Optimized query - avoid N+1 problem
# books = db.query(Book).options(
#     joinedload(Book.author),
#     joinedload(Book.reviews)
# ).all()









# from contextlib import asynccontextmanager

# @asynccontextmanager
# async def transaction_scope(session: AsyncSession):
#     try:
#         yield session
#         await session.commit()
#     except Exception:
#         await session.rollback()
#         raise
#     finally:
#         await session.close()

# # Usage
# async with transaction_scope(session) as tx:
#     # Multiple operations in one transaction
#     await tx.execute(...)
#     await tx.execute(...)
    
    
#     # Bad - loads all into memory
# all_books = db.query(Book).all()
# titles = [book.title for book in all_books]

# # Good - use generator for large datasets
# def get_book_titles(db):
#     for book in db.query(Book).yield_per(100):
#         yield book.title.upper()

# # Even better - async generator
# async def get_books_stream(db: AsyncSession):
#     result = await db.stream(select(Book))
#     async for book in result.scalars():
#         yield book
        
        
        
        
        
        
        
# from functools import wraps
# import time

# def cache_response(expire_time: int = 60):
#     def decorator(func):
#         cache = {}
        
#         @wraps(func)
#         async def wrapper(*args, **kwargs):
#             key = str(args) + str(kwargs)
#             if key in cache:
#                 result, timestamp = cache[key]
#                 if time.time() - timestamp < expire_time:
#                     return result
            
#             result = await func(*args, **kwargs)
#             cache[key] = (result, time.time())
#             return result
#         return wrapper
#     return decorator

# @app.get("/books/{book_id}")
# @cache_response(expire_time=300)
# async def get_book(book_id: int):
#     # This will be cached for 5 minutes
#     pass
        
        
        
        
        
        
# from enum import Enum

# class BookStatus(str, Enum):
#     AVAILABLE = "available"
#     BORROWED = "borrowed"
#     RESERVED = "reserved"
#     MAINTENANCE = "maintenance"

# class BookUpdate(BaseModel):
#     status: Optional[BookStatus] = None
    
# # In your endpoint
# @app.patch("/books/{book_id}/status")
# async def update_status(
#     book_id: int, 
#     status: BookStatus,  # Auto-validated!
#     db: Session = Depends(get_db)
# ):
#     # status is guaranteed to be one of the enum values
#     pass














        
        
        