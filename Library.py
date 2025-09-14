# Library System 
""" 
Features on the Library :
    Add Book in Library
    List of Books
    Remove book from the Library
    Borrow Book from the Library
    Return Book to Library
"""
import mysql.connector
from book import Book  

class Library:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="12345678",
            database="Library"
        )
        self.cursor = self.conn.cursor()
        print('Connection is opened')

    def list_book(self):
        self.cursor.execute("SELECT * FROM Book")
        books = self.cursor.fetchall() # a list of tuples
        if not books:
            print("\nNo books added")
        else:
            print("\nAvailable Books:")
            for BID, title, author, is_borrowed in books:
                book = Book(BID, title, author, is_borrowed)
                print(book.get_details())

    def add_book(self, title, author, category):
        self.cursor.execute(
            "INSERT INTO Book (title, author, is_borrowed) VALUES (%s, %s, %s)",
            (title, author, False)
        )
        book_id = self.cursor.lastrowid
        self.cursor.execute(
            "INSERT INTO Category (category, book_id) VALUES (%s, %s)",
            (category, book_id)
        )
        self.conn.commit()
        print('Book added successfully')

    def remove_book(self, BID):
        self.cursor.execute("DELETE FROM Borrow WHERE BID=%s", (BID,))
        self.cursor.execute("DELETE FROM Category WHERE BID=%s", (BID,))
        self.cursor.execute("DELETE FROM Book WHERE BID=%s", (BID,))
        self.conn.commit()
        print(f"Book with id: {BID} has been removed")

    def add_customer(self, name, email, phone, address):
        self.cursor.execute(
            "INSERT INTO Customer(name,email,phone,address) VALUES (%s, %s, %s, %s)",
            (name, email, phone, address)
        )
        self.conn.commit()
        print('Customer added successfully')

    def borrow_book(self, BID, CID):
        self.cursor.execute("SELECT is_borrowed FROM Book WHERE BID=%s", (BID,))
        result = self.cursor.fetchone()
        if not result:
            print("\nBook not found")
            return
        if result[0]:
            print("Book is already borrowed")
            return

        self.cursor.execute("UPDATE Book SET is_borrowed=True WHERE BID=%s", (BID,))
        self.cursor.execute("INSERT INTO Borrow (BID, customer_id) VALUES (%s, %s)", (BID, CID))
        self.conn.commit()
        print("Book is borrowed successfully")

    def return_book(self, BID):
        self.cursor.execute("UPDATE Book SET is_borrowed=False WHERE BID=%s", (BID,))
        self.cursor.execute("DELETE FROM Borrow WHERE BID=%s", (BID,))
        self.conn.commit()
        print("Book returned successfully")

    def close_connection(self):
        self.cursor.close()
        self.conn.close()
        print("Connection is closed")


