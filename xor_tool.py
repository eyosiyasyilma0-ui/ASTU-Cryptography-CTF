
# Python XOR Decryption Tool
# This program decrypts HEX ciphertext using a single-byte XOR key.

# Ask the user to enter the key in decimal.
try:
    key = int(input("Enter XOR key (0-255): "))

    # Check that the key is a valid single byte.
    if key < 0 or key > 255:
        raise ValueError("Key must be between 0 and 255.")

    # Ask the user for the encrypted message in HEX.
    ciphertext_hex = input("Enter HEX ciphertext: ")

    # Convert HEX text into bytes.
    ciphertext = bytes.fromhex(ciphertext_hex)

    # Decrypt each byte using XOR with the same key.
    plaintext = bytes(byte ^ key for byte in ciphertext)

    # Display the restored original data.
    print("Restored original data:", plaintext.decode("utf-8", errors="replace"))

except ValueError as error:
    print("Input error:", error)

