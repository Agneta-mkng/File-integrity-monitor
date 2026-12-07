# File Integrity Monitor
This repository contains the project undertaken during the one month remote internship.  

The project entails building a Python tool that detects when files in a folder are added, changed or deleted using cryptographic hashes.

## Deliverables
### Week 1
Reading files in binary mode with Python.  
Writing Python script that calculates SHA-256 hashes for files using the Hashlib module.  

**What the script does**
- `hash_file(file_path)` reads a file in 4096-byte chunks and returns its SHA-256 hash.
- It prints the hash of every file in `test_folder`, next to the file's name.
- It catches `OSError`, so one missing or unreadable file doesn't stop the others. 

**Errors I hit**
- `TypeError`  
I used `name` as a function with `()` instead of reading it as a property.
- `FileNotFoundError`  
The file name in my path didn't match the real file name.

**Code-review findings**
- The loop reopened the file on every pass.
- I called `.encode()` on data that was already bytes.
- The `return` was inside the loop.
- I compared the result of `read()` to `""` instead of `b""`, so the loop would never have stopped.

**Checks I ran**
1. The Hash values remained the same no matter the number of times the code was run.
2. A change in file2.txt led to the hash value changing considerably.

**SHA-256 vs SHA-1**  
SHA-1 produces 160-bit hash while SHA-256 produces a 256-bit hash.  
***Why SHA-256 over SHA-1?***
1. Collision Resistance.  
SHA-1 is vulnerable to collision attacks. In 2017, Google's SHAttered attack proved two different PDFs could have the same SHA-1 hash. SHA-256 has no known practical collision attack.
2. Output Size.  
SHA-1 = 160-bit (2^160 possibilities). SHA-256 = 256-bit (2^256 possibilities). That makes brute-force attacks on SHA-256 computationally infeasible.
3. Industry Standard.  
NIST deprecated SHA-1 for digital signatures in 2011, and major browsers stopped trusting SHA-1 certificates in 2017. SHA-256 is now the standard for file integrity, TLS/SSL, and blockchain.

## Week 2





> ⚠️ **Disclaimer:** 
This tool only monitors your own test folder. Scanning or attacking systems you do not own or do not have written permission to test is illegal. Only run these tools on systems and folders you own or have explicit written permission to analyze.