# Secure File Encryption Tool

This project implements a secure file encryption and integrity verification system using Python.

## Features
- AES-based symmetric encryption (Fernet)
- File decryption using secret key
- SHA-256 hashing for integrity verification
- Detection of file tampering

## Concepts Used
- Cryptography (AES, symmetric encryption)
- Hashing (SHA-256)
- File handling in Python

## How It Works
1. A secret key is generated and stored securely
2. Files are encrypted using AES-based encryption
3. A hash is generated to ensure integrity
4. Files can be decrypted only using the correct key

## Future Improvements
- Add password-based key derivation
- Implement asymmetric encryption (RSA)
- GUI interface

## Author
Akarsh AG