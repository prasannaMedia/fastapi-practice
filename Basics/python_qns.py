from typing import List, Dict, Optional, Union

def validate_user(data: Dict[str, Union[str, int]]) -> bool:
    """
    Validate user data with proper type hints
    Required fields: name (str), age (int), email (str)
    Optional: phone (str)
    Return True if valid, False otherwise
    """
    # Your code here
    pass

# Test cases
print(validate_user({"name": "John", "age": 25, "email": "john@example.com"}))  # True
print(validate_user({"name": "John", "age": "25"}))  # False - age should be int





import time
from functools import wraps

def timing_decorator(func):
    """
    Create a decorator that prints:
    - Function name
    - Execution time in milliseconds
    - Return value
    """
    # Your code here
    pass

@timing_decorator
def slow_function(n: int) -> int:
    time.sleep(1)
    return n * 2

# Should print: "slow_function took 1000ms and returned 10"
result = slow_function(5)






class FileManager:
    """
    Context manager that:
    1. Opens a file
    2. Logs when file is opened
    3. Automatically closes file
    4. Logs when file is closed
    5. Handles exceptions gracefully
    """
    def __init__(self, filename: str, mode: str):
        # Your code here
        pass
    
    def __enter__(self):
        # Your code here
        pass
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        # Your code here
        pass

# Usage
with FileManager("test.txt", "w") as f:
    f.write("Hello World")
    
    
    
    
    
    
    
    
    
    
class FileManager:
    """
    Context manager that:
    1. Opens a file
    2. Logs when file is opened
    3. Automatically closes file
    4. Logs when file is closed
    5. Handles exceptions gracefully
    """
    def __init__(self, filename: str, mode: str):
        # Your code here
        pass
    
    def __enter__(self):
        # Your code here
        pass
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        # Your code here
        pass

# Usage
with FileManager("test.txt", "w") as f:
    f.write("Hello World")
    
    
    
    
    
    
    
    
    
    
    
    
    
    
users = [
    {"name": "Alice", "age": 25, "active": True},
    {"name": "Bob", "age": 17, "active": False},
    {"name": "Charlie", "age": 30, "active": True},
    {"name": "David", "age": 16, "active": True},
]

# Task: Get names of active users over 18 using list comprehension
# Expected: ["Alice", "Charlie"]





def fibonacci_generator(limit: int):
    """
    Generate fibonacci numbers up to limit
    Use yield, not return
    """
    # Your code here
    pass

# Usage
for num in fibonacci_generator(100):
    print(num)  # 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
class InvalidAgeError(Exception):
    """Custom exception for invalid age"""
    pass

class InvalidEmailError(Exception):
    """Custom exception for invalid email"""
    pass

def register_user(name: str, age: int, email: str) -> dict:
    """
    Register user with validation:
    - Age must be between 18 and 100
    - Email must contain '@'
    - Raise custom exceptions for errors
    - Return user dict if valid
    """
    # Your code here
    pass

# Test
try:
    user = register_user("John", 15, "john@example.com")
except InvalidAgeError as e:
    print(f"Age error: {e}")
    
    
    
    
    
    
    
    
    
    
    
    
    
    
# Input data
books = [
    {"title": "Book1", "author": "Author1", "price": 10.99, "stock": 5},
    {"title": "Book2", "author": "Author1", "price": 15.99, "stock": 0},
    {"title": "Book3", "author": "Author2", "price": 8.99, "stock": 3},
]

# Task 1: Group books by author
# Expected: {"Author1": [book1, book2], "Author2": [book3]}

# Task 2: Calculate total inventory value (price * stock) per author

# Task 3: Find books out of stock using filter()







class Book:
    """
    Properties: title, author, price, stock
    Methods:
    - add_stock(quantity) -> increase stock
    - sell(quantity) -> decrease stock, raise error if not enough
    - get_value() -> return price * stock
    - __str__() -> return formatted string
    """
    pass

class Inventory:
    """
    Manage multiple books
    Methods:
    - add_book(book) -> add book to inventory
    - total_value() -> sum of all book values
    - search_by_author(name) -> return list of books
    - low_stock(threshold) -> books with stock below threshold
    """
    pass

# Test
book1 = Book("Python Basics", "John Doe", 29.99, 10)
book1.sell(3)
print(book1)  # "Python Basics by John Doe - $29.99 (7 in stock)"


















from functools import reduce

prices = [10.50, 20.00, 5.99, 15.75, 30.00]

# Task 1: Add 10% tax using map()
# Task 2: Filter prices > $15 using filter()
# Task 3: Calculate total using reduce()
# Task 4: Sort prices and get top 3 using lambda

# One-liner challenge: do all above in single expression












import asyncio

async def fetch_data(url: str, delay: int) -> dict:
    """
    Simulate API call:
    - Wait for 'delay' seconds
    - Return {"url": url, "status": "success"}
    """
    # Your code here
    pass

async def fetch_multiple(urls: list) -> list:
    """
    Fetch multiple URLs concurrently using asyncio.gather()
    Return list of results
    """
    # Your code here
    pass

# Test
urls = ["api.com/users", "api.com/posts", "api.com/comments"]
results = asyncio.run(fetch_multiple(urls))











from dataclasses import dataclass
from typing import Optional

@dataclass
class User:
    """
    Use dataclass with:
    - name: str (required, min 3 chars)
    - email: str (required, must contain @)
    - age: int (required, 18-100)
    - phone: Optional[str]
    
    Add __post_init__ for validation
    Raise ValueError if invalid
    """
    pass

# Test
user = User(name="Jo", email="invalid", age=150)  # Should raise ValueError





data = """name,age,city
Alice,25,New York
Bob,30,London
Charlie,35,Paris"""

def parse_csv(data: str) -> list[dict]:
    """
    Parse CSV string into list of dictionaries
    Handle edge cases (empty lines, extra spaces)
    """
    # Your code here
    pass

def filter_and_sort(users: list[dict], min_age: int) -> list[dict]:
    """
    Filter users by age and sort by name
    """
    # Your code here
    pass













def validate_password(password: str) -> tuple[bool, list[str]]:
    """
    Check password strength:
    - At least 8 characters
    - Contains uppercase and lowercase
    - Contains digit
    - Contains special character (!@#$%^&*)
    
    Return: (is_valid, list_of_errors)
    """
    # Your code here
    pass

# Test
is_valid, errors = validate_password("weak")
print(f"Valid: {is_valid}, Errors: {errors}")




users_2024 = {"alice@example.com", "bob@example.com", "charlie@example.com"}
users_2025 = {"bob@example.com", "charlie@example.com", "david@example.com"}

# Task 1: Find users who left (in 2024 but not 2025)
# Task 2: Find new users (in 2025 but not 2024)
# Task 3: Find active both years
# Task 4: Find all unique users ever








def require_auth(func):
    """Check if user is authenticated"""
    pass

def rate_limit(max_calls: int):
    """Limit function calls to max_calls per minute"""
    pass

def log_calls(func):
    """Log every function call"""
    pass

@log_calls
@rate_limit(max_calls=5)
@require_auth
def process_payment(amount: float):
    return f"Processed ${amount}"







from typing import Any, Callable
import time

class Cache:
    """
    Implement a cache with:
    - set(key, value, ttl) -> store with time-to-live
    - get(key) -> return value or None if expired
    - delete(key) -> remove from cache
    - clear() -> clear all
    - size() -> number of items
    """
    pass

# Bonus: Create a @cached decorator using this Cache class















    
    
    
    
    
    
    
    