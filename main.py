from Library import Library

lib= Library()
while True:
    print('\n...................Library menu................')
    print("1. List Books")
    print("2. Add Book")
    print("3. Remove Book")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. Add Customer")
    print("7. Exit")
    choice= int(input("Enter Your Choice: "))
    if choice==1:
        lib.list_book()
    
    elif choice==2:
        title= input("Enter The Book title: ")
        author= input("Enter The Book author: ")
        category=input("Enter The Book category: ")
        lib.add_book(title, author, category)
    
    elif choice==3:
        BID=int(input("Enter The Book ID: "))
        lib.remove_book(BID)
    
    elif choice==4:
        BID=int(input("Enter The Book ID: "))
        CID=int(input("Enter The Cutomer ID: "))
        lib.borrow_book(BID, CID)
        
    elif choice==5:
        BID=int(input("Enter your Book ID: "))
        lib.return_book(BID)
    
    elif choice==6 :
        name= input("Enter Customer name: ") 
        email= input("Enter Customer email: ")
        phone=input("Enter Customer phone: ")
        address= input("Enter Customer address: ")
        lib.add_customer(name, email, phone, address)
    elif choice== 7:
        lib.close_connection()
        break