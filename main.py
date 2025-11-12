import sqlite3

# Connect to SQLite database (creates one if it doesn't exist)
conn = sqlite3.connect('library.db')
cursor = conn.cursor()

# Create table if not exists
cursor.execute('''
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    year INTEGER,
    isbn TEXT UNIQUE
)
''')
conn.commit()


# Function to add a new book
def add_book(title, author, year, isbn):
    try:
        cursor.execute("INSERT INTO books (title, author, year, isbn) VALUES (?, ?, ?, ?)",
                       (title, author, year, isbn))
        conn.commit()
        print("\n✅ Book added successfully!")
    except sqlite3.IntegrityError:
        print("\n⚠️ Book with this ISBN already exists.")


# Function to view all books
def view_books():
    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()
    if books:
        print("\n📚 All Books:")
        for book in books:
            print(f"ID: {book[0]}, Title: {book[1]}, Author: {book[2]}, Year: {book[3]}, ISBN: {book[4]}")
    else:
        print("\n⚠️ No books found.")


# Function to search for books
def search_books(keyword):
    cursor.execute("SELECT * FROM books WHERE title LIKE ? OR author LIKE ? OR isbn LIKE ?",
                   (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%"))
    books = cursor.fetchall()
    if books:
        print("\n🔍 Search Results:")
        for book in books:
            print(f"ID: {book[0]}, Title: {book[1]}, Author: {book[2]}, Year: {book[3]}, ISBN: {book[4]}")
    else:
        print("\n⚠️ No matching books found.")


# Function to update a book
def update_book(book_id, title, author, year, isbn):
    cursor.execute("UPDATE books SET title=?, author=?, year=?, isbn=? WHERE id=?",
                   (title, author, year, isbn, book_id))
    conn.commit()
    if cursor.rowcount > 0:
        print("\n✅ Book updated successfully!")
    else:
        print("\n⚠️ Book ID not found.")


# Function to delete a book
def delete_book(book_id):
    cursor.execute("DELETE FROM books WHERE id=?", (book_id,))
    conn.commit()
    if cursor.rowcount > 0:
        print("\n🗑️ Book deleted successfully!")
    else:
        print("\n⚠️ Book ID not found.")


# Main menu
def menu():
    while True:
        print("\n======= 📖 Library Management System =======")
        print("1. Add Book")
        print("2. View All Books")
        print("3. Search Book")
        print("4. Update Book")
        print("5. Delete Book")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ")

        if choice == '1':
            title = input("Enter title: ")
            author = input("Enter author: ")
            year = input("Enter year: ")
            isbn = input("Enter ISBN: ")
            add_book(title, author, year, isbn)

        elif choice == '2':
            view_books()

        elif choice == '3':
            keyword = input("Enter keyword to search: ")
            search_books(keyword)

        elif choice == '4':
            book_id = input("Enter Book ID to update: ")
            title = input("Enter new title: ")
            author = input("Enter new author: ")
            year = input("Enter new year: ")
            isbn = input("Enter new ISBN: ")
            update_book(book_id, title, author, year, isbn)

        elif choice == '5':
            book_id = input("Enter Book ID to delete: ")
            delete_book(book_id)

        elif choice == '6':
            print("\n👋 Exiting Library Management System...")
            break

        else:
            print("\n⚠️ Invalid choice! Please try again.")


# Run the program
if __name__ == '__main__':
    menu()
    conn.close()
