stack = []
stack_limit = 5

def push():
    if len(stack) == stack_limit :
        print("\nStack OverFlow")
    else:
        element = int(input("\nEnter the element : "))
        stack.append(element)
def pope():
    if not stack:
        print("\nStack UnderFlow")
    else:
        stack.pop()

def display():
    print(stack)


while True :
    print("\n===== STACK MENU =====")
    print("1. Push")
    print("2. Pop")
    print("3. Display")
    print("4. Exit")
    choice = int(input("Enter your choice"))

    match choice :
        case 1:
            push()
        case 2:
            pope()
        case 3:
            display()
        case 4:
            break
        case _:
            print("Invalid choice. Please select from 1 to 4.")