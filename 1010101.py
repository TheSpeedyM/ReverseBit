def decimal_to_binary(decimal_input):
    """Converts a decimal integer to a binary string."""
    if decimal_input == 0:
        return "0"
    
    binary_str = ""
    temp_val = decimal_input
    while temp_val > 0:
        remainder = temp_val % 2
        binary_str = str(remainder) + binary_str
        temp_val = temp_val // 2
    return binary_str

def reverse_string(text):
    """Reverses the provided string."""
    return text[::-1]

def main():
    try:
     
        user_val = int(input("Enter a decimal number: "))
        
        # 1. Convert to Binary
        binary_result = decimal_to_binary(user_val)

        reversed_binary = reverse_string(binary_result)

        print(f"--- Results ---")
        print(f"Original Decimal: {user_val}")
        print(f"Binary String:    {binary_result}")
        print(f"Reversed Binary:  {reversed_binary}")
        
    except ValueError:
        print("Invalid input! Please enter a whole number.")

if __name__ == "__main__":
    main()