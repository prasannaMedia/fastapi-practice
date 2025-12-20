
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
    
    
    
out_of_stocks_books=list(filter(lambda b:b["stock"] ==0,books))

print("out_of_stocks_books",out_of_stocks_books)