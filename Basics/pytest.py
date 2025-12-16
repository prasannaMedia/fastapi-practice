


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


grouped={}

for book in books:
    key=book["author"]
    
    if key not in grouped:
        grouped[key]=[]
        print(grouped)
        
    grouped[key].append(book["title"])



print(grouped)




inventory_value={}


for book in books:
    author=book["author"]
    value=book["price"]*book["stock"]
    
    
    if author not in  inventory_value:
        inventory_value[author]=0
        
    inventory_value[author]+=value
    

print("inventory_value",inventory_value)
        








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



