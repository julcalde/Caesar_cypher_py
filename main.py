def caesar(text, shift, encrypt=True):
    if not isinstance(shift, int):
        return 'Shift must be an integer value.'
    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25.'
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    if not encrypt:
        shift = -shift
   
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    encrypted_text = text.translate(translation_table)
    return encrypted_text

def encrypt(text, shift):
    return caesar(text, shift)

def decrypt(text, shift):
    return caesar(text, shift, encrypt=False)


def main():
    print("=== Caesar Cipher Program ===")
    print("This program encrypts or decrypts text using the Caesar cipher.\n")
    
    while True:
        # Ask for encryption or decryption
        while True:
            choice = input("Do you want to (e)ncrypt or (d)ecrypt? (or 'q' to quit): ").strip().lower()
            if choice in ['e', 'encrypt']:
                mode = 'encrypt'
                break
            elif choice in ['d', 'decrypt']:
                mode = 'decrypt'
                break
            elif choice in ['q', 'quit']:
                print("Goodbye!")
                return
            else:
                print("Please enter 'e' for encrypt, 'd' for decrypt, or 'q' to quit.")
        
        # Get the text
        text = input("Enter the text to {}: ".format(mode)).strip()
        if not text:
            print("Error: Text cannot be empty.\n")
            continue
        
        # Get the shift amount
        while True:
            shift_input = input("Enter the shift value (1-25): ").strip()
            if shift_input.isdigit():
                shift = int(shift_input)
                if 1 <= shift <= 25:
                    break
                else:
                    print("Shift must be between 1 and 25.")
            else:
                print("Please enter a valid integer.")
        
        # Perform the operation
        if mode == 'encrypt':
            result = encrypt(text, shift)
        else:
            result = decrypt(text, shift)
        
        # Check if result is a string error message
        if isinstance(result, str) and result.startswith('Shift must'):
            print("Error:", result)
        else:
            print("\nResult:")
            print(result)
            print()  # Empty line for readability
        
        # Ask if user wants to continue
        while True:
            again = input("Do you want to perform another operation? (y/n): ").strip().lower()
            if again in ['y', 'yes']:
                print()  # Empty line
                break
            elif again in ['n', 'no']:
                print("Thank you for using the Caesar Cipher program. Goodbye!")
                return
            else:
                print("Please answer with 'y' or 'n'.")


# Run the program
if __name__ == "__main__":
    main()