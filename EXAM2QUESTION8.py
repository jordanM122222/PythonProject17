# Function to check if a number is even
def is_even(number):
    return number % 2 == 0

# Main program
def main():
    # Prompt the user for an integer
    num = int(input("Enter an integer: "))

    # Use the is_even function to check the number
    if is_even(num):
        print(f"The number {num} is even.")
    else:
        print(f"The number {num} is odd.")

# Run the main function
if __name__ == "__main__":
    main()
