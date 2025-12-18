# Prompt the user to enter a number
number_input = input("Enter a number to check if it's even or odd: ")

# Convert the input string to an integer
try:
    number = int(number_input)

    # Check if the number is even using the modulo operator (%)
    # A number is even if the remainder when divided by 2 is 0
    if number % 2 == 0:
        print(f"The number {number} is Even.")
    else:
        print(f"The number {number} is Odd.")

except ValueError:
    print("Invalid input. Please enter a whole number.")

    ##udapte1
    ##update22
    ##update 33
print("Helloo")




