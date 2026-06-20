books = []

def add_book():
    try:
        book = {
            "id": input("Nhap ma sach: "),
            "title": input("Nhap ten sach: "),
            "author": input("Nhap tac gia: "),
            "quantity": int(input("Nhap so luong: "))
        }

        if book["quantity"] < 0:
            raise Exception("So luong khong duoc am")

        books.append(book)
        print("Them thanh cong")

    except ValueError:
        print("Nhap sai dinh dang")
    except Exception as e:
        print(e)


def display_books():
    if len(books) == 0:
        print("Danh sach rong")
    else:
        for book in books:
            print(book)


def find_book(book_id):
    for book in books:
        if book["id"] == book_id:
            return book
    return None


def borrow_book():
    book_id = input("Nhap ma sach: ")

    book = find_book(book_id)

    if book is None:
        print("Ma sach khong ton tai")
        return

    try:
        if book["quantity"] == 0:
            raise Exception("Sach da het")

        book["quantity"] -= 1
        print("Muon sach thanh cong")

    except Exception as e:
        print(e)


def return_book():
    book_id = input("Nhap ma sach: ")

    book = find_book(book_id)

    if book is None:
        print("Ma sach khong ton tai")
        return

    book["quantity"] += 1
    print("Tra sach thanh cong")


def delete_book():
    book_id = input("Nhap ma sach: ")

    book = find_book(book_id)

    if book:
        books.remove(book)
        print("Da xoa")
    else:
        print("Ma sach khong ton tai")


def sort_books():
    books.sort(key=lambda x: x["quantity"])
    print("Da sap xep")


def main():

    while True:

        print("\n===== LIBRARY =====")
        print("1. Them sach")
        print("2. Hien thi")
        print("3. Tim sach")
        print("4. Muon sach")
        print("5. Tra sach")
        print("6. Xoa sach")
        print("7. Sap xep")
        print("0. Thoat")

        choice = input("Nhap lua chon: ")

        if choice == "1":
            add_book()

        elif choice == "2":
            display_books()

        elif choice == "3":
            book = find_book(input("Nhap ma sach: "))
            print(book if book else "Khong tim thay")

        elif choice == "4":
            borrow_book()

        elif choice == "5":
            return_book()

        elif choice == "6":
            delete_book()

        elif choice == "7":
            sort_books()

        elif choice == "0":
            break

        else:
            print("Lua chon khong hop le")


main()
