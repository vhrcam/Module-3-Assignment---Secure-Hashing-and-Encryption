# Cryptography Demo App

## Overview
This project demonstrates basic cryptography concepts using Python. It includes:
- SHA-256 hashing for text and files
- Caesar cipher encryption and decryption
- A simple role-based login system
- Digital signature simulation using OpenSSL

The project shows how randomness, hashing, and encryption work together to secure data.

## Features

### Login System
- Users log in with a username and password
- Passwords are stored using SHA-256 hashing
- Role-based access:
  - Admin: full access
  - User: limited access

### SHA-256 Hashing
- Converts input text into a fixed-length hash
- Used to verify data integrity
- Can also hash files

### Caesar Cipher
- Simple substitution cipher
- Encrypts and decrypts text using a shift value

### Digital Signatures (OpenSSL)
- Uses public/private key pairs
- Signs and verifies files
- Ensures data authenticity and integrity

## How to Run

Run the program with:

python main.py

## Login Credentials

Admin:
Username: admin
Password: admin123

User:
Username: user
Password: user123

## OpenSSL Commands

Generate keys:
openssl genrsa -out private.pem 2048
openssl rsa -in private.pem -pubout -out public.pem

Sign a file:
openssl dgst -sha256 -sign private.pem -out signature.bin message.txt

Verify a signature:
openssl dgst -sha256 -verify public.pem -signature signature.bin message.txt

## Learning Outcomes

- Understanding how randomness affects cryptographic strength
- Implementing SHA-256 hashing
- Using a substitution cipher for encryption
- Demonstrating digital signatures with key pairs
- Applying role-based access control

## Notes

- Weak randomness can make cryptographic systems vulnerable
- Strong hashing and secure key generation are essential
- Always use trusted cryptographic libraries in real-world applications
