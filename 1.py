# Define the Book class
class Book:
    # Constructor to initialize values
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    # Method to display book information
    def display_info(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Price: Rs.{self.price}")

    # Method to update the price
    def update_price(self, new_price):
        self.price = new_price
        print(f"Price updated to Rs.{self.price}")


# --- Demonstration ---
# Create a Book object with sample data
book1 = Book("Python Programming", "Guido van Rossum", 500)

# Display info
print("\nBook Details:")
book1.display_info()

# Update the price
print("\nUpdating Price...")
book1.update_price(650)

# Display info again
print("\nUpdated Book Details:")
book1.display_info()
