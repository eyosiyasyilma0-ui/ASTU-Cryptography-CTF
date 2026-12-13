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

