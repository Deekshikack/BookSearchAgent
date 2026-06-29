from tools import book_search


print("Book Agent Started")
print("Type exit to stop\n")


while True:

    user = input("You : ")

    if user.lower() == "exit":
        print("Goodbye!")
        break

    answer = book_search(user)

    print("\nAgent:\n")
    print(answer)
    print()