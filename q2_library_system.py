def add_book(catalog, book_id, title, author, year):
    catalog[book_id] = (title, author, year)
    print(f"Book '{title}' added.")

def borrow_book(catalog, borrowed_books, book_id):
    if book_id in catalog and book_id not in borrowed_books:
        borrowed_books.append(book_id)
        print(f"Book ID {book_id} borrowed.")
    else:
        print(f"Book ID {book_id} cannot be borrowed.")

def return_book(borrowed_books, book_id):
    if book_id in borrowed_books:
        borrowed_books.remove(book_id)
        print(f"Book ID {book_id} returned.")
    else:
        print(f"Book ID {book_id} was not borrowed.")

def register_member(members, member_id):
    members.add(member_id)
    print(f"Member {member_id} registered.")

def show_available(catalog, borrowed_books):
    print("\nAvailable Books:")
    for book_id, details in catalog.items():
        if book_id not in borrowed_books:
            title, author, year = details
            print(f"ID: {book_id}, Title: {title}, Author: {author}, Year: {year}")

def main():
    catalog = {}
    borrowed_books = []
    members = set()

    add_book(catalog, 101, "Python Basics", "John Smith", 2020)
    add_book(catalog, 102, "Data Structures", "Alice Brown", 2019)
    add_book(catalog, 103, "Machine Learning", "David Lee", 2022)
    add_book(catalog, 104, "Database Systems", "James Clark", 2021)

    register_member(members, 1)
    register_member(members, 2)
    register_member(members, 1)

    borrow_book(catalog, borrowed_books, 101)
    borrow_book(catalog, borrowed_books, 103)

    return_book(borrowed_books, 101)

    show_available(catalog, borrowed_books)

    print("\nMembers:", members)
    print("Borrowed Books:", borrowed_books)

main()