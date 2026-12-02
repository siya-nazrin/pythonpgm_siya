class publisher:
    def __init__(self, name):
        self.name = name

class book(publisher):
    def __init__(self, name, title, author):
        publisher.__init__(self, name)
        self.title = title
        self.author = author

class python(book):
    def __init__(self, name, title, author, price, pages):
        book.__init__(self, name, title, author)
        self.price = price
        self.pages = pages

    def display(self):
        print("\nBook Details:")
        print("Publisher:", self.name)
        print("Title:", self.title)
        print("Author:", self.author)
        print("Price:", self.price)
        print("Number of Pages:", self.pages)


name = input("Enter publisher name: ")
title = input("Enter book title: ")
author = input("Enter author name: ")
price = int(input("Enter book price: "))
pages = int(input("Enter number of pages: "))

p = python(name, title, author, price, pages)
p.display()
