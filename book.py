class Book:
    def __init__(self, BID, title, author, is_borrowed=False):
        self.BID = BID
        self.title = title
        self.author = author
        self.is_borrowed = is_borrowed
    
    def get_details(self):
        if self.is_borrowed:
            status = "Book is not available"
        else:
            status = "Book is available"
            
        return f"BID: {self.BID}, Title: {self.title}, Author: {self.author}, Status: {status}"

