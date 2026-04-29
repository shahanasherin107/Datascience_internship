class book:
    def __init__(self, name, author):
        self.name = name
        self.author = author
name = input("Enter book name: ")
author = input("Enter author: ")
b = book(name, author)

fp = open("books.txt", "w")
fp.write(b.name + "," + b.author + "\n")
fp.close()
print("Book saved!")

print("\nBooks :")
fp = open("books.txt", "r")

for line in fp:
    print("Name:", name, "| Author:", author)

fp.close()
    
