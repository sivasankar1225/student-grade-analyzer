import json

# Step 1: Read existing data
with open("inventory.json", "r") as file:
    inventory = json.load(file)

print("Total books before update:", len(inventory))

# Step 2: Create new book
new_book = {
    "title": "Atomic Habits",
    "author": "James Clear",
    "price": 14.99,
    "in_stock": True
}

# Step 3: Add to list
inventory.append(new_book)

# Step 4: Write back to file
with open("inventory.json", "w") as file:
    json.dump(inventory, file, indent=4)

print("Book added successfully.")
print("\nInventory List:")

with open("inventory.json", "r") as file:
    updated_inventory = json.load(file)

for book in updated_inventory:
    print(f"Title: {book['title']} | Author: {book['author']} | Price: ${book['price']}")