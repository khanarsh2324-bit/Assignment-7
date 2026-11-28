# Assignment-7 | Given Program 7: Create a Phone Book Using a Dictionary

phone_book = {}

phone_book["Rahul"] = "9876543210"
phone_book["Neha"] = "9123456789"
phone_book["Amit"] = "9988776655"

name = input("Enter name to search: ")

if name in phone_book:
    print("Phone Number:", phone_book[name])
else:
    print("Contact not found.")
