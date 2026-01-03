# Caesar Cipher Program

A simple, interactive Python program that implements the classic Caesar Cipher for encrypting and decrypting text messages.

## Features

- Encrypt or decrypt any text using the Caesar cipher
- Supports both uppercase and lowercase letters
- Preserves non-alphabetic characters (numbers, punctuation, spaces, etc.)
- Shift values from 1 to 25
- User-friendly command-line interface
- Input validation with clear error messages
- Option to perform multiple operations in one session
- Easy to quit at any time

## How to Use

1. Save the code to a file, e.g., `caesar_cipher.py`
2. Run the program:
   ```bash
   python caesar_cipher.py

3. Follow the prompts:
    Choose whether to **encrypt** (e) or **decrypt** (d)
    Enter the text you want to process
    Enter a shift value between 1 and 25
    View the result
    Choose to perform another operation or quit

### Example
    Do you want to (e)ncrypt or (d)ecrypt? (or 'q' to quit): e
    Enter the text to encrypt: Hello, World!
    Enter the shift value (1-25): 5

    Result:
    Mjqqt, Btwqi!

    Do you want to perform another operation? (y/n): n
    Thank you for using the Caesar Cipher program. Goodbye!

## Requirements

Python 3.x
No external libraries required

## About the Caesar Cipher
The Caesar cipher is one of the simplest and oldest encryption techniques. It shifts each letter in the plaintext by a fixed number of positions in the alphabet. This program uses a positive shift for encryption and the equivalent negative shift for decryption.
Enjoy experimenting with this historical encryption method!