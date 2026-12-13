# Project Overview

This project contains my solutions to four cryptography challenges. 
I used Kali Linux terminal commands and Python to decode messages, identify a hash, recover an XOR key, and build a reusable XOR decryption tool. 
# Practical Evidence
Screenshots of my practical exercises are included in the screenshots directory. 
The detailed explanations and practical observations are documented in the writeup directory.
# Mission 01: Binary Code

Objective: Convert binary data into readable ASCII text.

Method:

Separated the binary message into groups of 8 bits.

Converted each group from binary to decimal.

Converted the decimal values into ASCII characters using Python.

Flag:astuEC{bits_make_bytes}

<img width="726" height="560" alt="image" src="https://github.com/user-attachments/assets/959ea4ce-9eef-4127-b5b0-9146654b0333" />

# Mission 02: Hash Detective

Objective: Identify the hashing algorithm and recover the original input.

Algorithm: SHA-256

Method:

Identified the hash as SHA-256.

Tested the candidate input hello.

Calculated its hash using sha256sum.

Compared the calculated hash with the supplied hash.

Result: The hashes matched, confirming the original input was hello.

Important: SHA-256 is a one-way hashing algorithm. The original input was recovered through candidate testing, not decryption.

Flag:astuEC{hello}

<img width="670" height="325" alt="image" src="https://github.com/user-attachments/assets/4dec5889-b427-4fbb-90e2-f6ba09262c35" />

# Mission 03: Multi-Layer Encoding

Objective: Decode a message that uses multiple encoding layers.

Methods:

1.Converted hexadecimal data into text using xxd -r -p.

2.Identified Base64 encoding.

3.Decoded the Base64 layers using base64 -d.

4.Combined the three recovered message parts.

Flag:astuEC{decode_the_layer}

<img width="805" height="904" alt="image" src="https://github.com/user-attachments/assets/df9c1b3c-30aa-4e33-986a-64574f0f5074" />

# Mission 04: XOR Missing Key

Objective: Recover the plaintext and the missing single-byte XOR key.

Method:

Converted the hexadecimal ciphertext into bytes.

Tested possible single-byte keys.

Identified the matching key as decimal 42 (hexadecimal 2a).

XOR-decrypted the ciphertext using the recovered key.

Recovered key: 42

Recovered plaintext:

astuEC{xor_needs_a_key}

Flag:

astuEC{xor_needs_a_key}

Python XOR Decryption Tool

The project includes xor_tool.py, a reusable Python program that:

Accepts a single-byte XOR key from the user.

Accepts ciphertext in hexadecimal format.

Converts HEX into bytes.

Decrypts the ciphertext using XOR.

Displays the restored original data.

Checks that the key is between 0 and 255.

<img width="787" height="891" alt="image" src="https://github.com/user-attachments/assets/4e389b85-ed44-4100-8ef3-f38318c8386d" />


