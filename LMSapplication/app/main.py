from library.library import library

def main():
    library = library("city library")
    
    while True:
        print("\n---library menu---")
        print("1.add book")
        print("2.list books")
        print("3.search books")
        print("4.add member")
        print("5.list member")
        print("6.borrow book")
        print("7.return book")
        print("0.exit")

        choice = input("enter choice: ").strip

        if choice == "1":
            book_id = int(input("book id: "))
            title = input("title: ")
            author = input("author: ")
            qty = (input("Quality:"))
            library.add_book(book_id,title,author)
            
        elif choice == "2":
            for book in library.list_books():
                print(book)

        elif choice == "3":
            q = input("search title: ")
            results = library.search_books(q)
            for book  in results:
                print(book)

        elif choice == "4":
            member_id = int(input("member ID:"))
            name =_id = input("name: ")
            library.add_member(member_id, name)

        elif choice == "5":
            for member in library.list_member():
             print(member)

        elif choice == "6":
            member_id = int(input("member ID"))
            book_id = int(input("book ID:"))
        if library.barrow_book(member_id,book_id):
            print("barrowed sucessfully")

        elif choice == "7":
                member_id =int (input("member ID: "))
                book_id = int(input("book ID: "))
        if library.return_book(member_id,book_id):
            print("returned succssfully")
        else:
            print("return failed")

    
