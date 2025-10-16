  #Smart Calculator with Memory
memory = 0

print("=== Smart Calculator with Memory ===")
print("Type 'exit' to stop the calculator.\n")

while True:
    # Ask user for input
    user_expression = input("Enter an arithmetic expression: ")

    # Allow user to exit
    if user_expression.lower() == "exit":
        print("\nThank you for using Smart Calculator! Goodbye 👋")
        break

    # Replace 'memory' keyword with stored value
    user_expression = user_expression.replace("memory", str(memory))

    try:
        # Safely evaluate the expression
        result = eval(user_expression)

        # Display the result
        print(f"Result: {result}\n")

        # Store the result in memory
        memory = result

    except ZeroDivisionError:
        # Handle division by zero
        print("Error: Division by zero is not allowed. Try again.\n")

    except Exception as error:
        # Handle any other invalid input
        print(f"Invalid expression! ({error})\n")
