CODEX @ TRACK v4.5 - Secure Crypto & Forensic Suite


​CODEX @ TRACK is a multi-functional security utility designed for manual data encoding, forensic binary scanning, and robust file/folder encryption using the AES-128 (Fernet) standard. Version 4.5 introduces "Active Defense" protocols, including Scorched Earth (auto-deletion on failed decryption) and Timed Volatility.



    ​🚀 Installation



​1. Prerequisites
​Ensure you have Python 3.x installed on your system.





​2. Required Libraries
​This script requires two external libraries for full functionality:
​cryptography: Handles the AES file encryption.
​colorama: Enables the rainbow banner and colored console output.



​Install them via terminal/command prompt:


pkg install Python (for termux)

pip install cryptography colorama

git clone https://github.com/trackbeatz/Encoder.git
3. Setup

4. 

​Place encoder.py in its own dedicated folder. The script will generate .key files and scan_report.txt in the directory where it is run.


    ​🛡️ Core Features


​1. Manual Encoder / Decoder / Hash
​A laboratory tool for quick text

conversion. Supports:

​Base64 & Hex: Encode and decode strings.
​Hashing: Generate MD5, SHA-1, SHA-256, and SHA-512 fingerprints for data integrity.
​2. Secure File & Folder Crypto (AES)


​The primary encryption engine. Features include:


​Bulk Folder Processing: Encrypt or decrypt an entire directory with a single key.


​Safety Filter: Automatically ignores .py and .key files to prevent accidental
self-locking.


​Scorched Earth Mode: If enabled during encryption, the file becomes "reactive." If an incorrect key is provided during a decryption attempt, the file is immediately and permanently deleted.



​Timed Volatility: After a successful decryption, you can set a 20-minute background timer. Once the time expires, the decrypted file is deleted.


​3. Deep File Scanner (Binary Safe)


​A forensic tool that "peeks" inside files (even binary blobs like .exe or .db files) to find:

​Potential User IDs (14-16 digits)


​API Tokens and Auth Keys


​IP Addresses


​Email Addresses


    ​📖 How To Use



​Step 1: Generate a Key


​Before encrypting, you must have a key.
​Run the script and select 2. Secure File/Folder Crypto.
​Select 1. Generate New Key.
​Give it a name (e.g., my.key). NEVER LOSE THIS FILE.


​Step 2: Encrypting Data
​Select 2. Encrypt.
​Provide the path to your file or folder

.
    ​Choose your mode:


​Standard: Secure encryption.


​Scorched Earth: Extreme security. (Deletes on wrong key attempt).

​Step 3: Decrypting Data
​Select 3. Decrypt.


​Provide the file path and the matching .key file.
​If the file was "Scorched," you must have the correct key or the file will be destroyed.


    ​⚠️ Safety Warning
​[!CAUTION]


SCORCHED EARTH POLICY: This feature is "one-strike." If you use the wrong key on a scorched file, the script will not ask for confirmation before deleting the file. There is no Recycle Bin recovery for this action. Use this mode only for highly sensitive, backed-up data.


    ​🛠️ Technical Details


​Encryption Standard: AES-128 in CBC mode with 256-bit HMAC for authentication (via Fernet).
​Scan Mode: UTF-8 with ignore error handling to ensure compatibility with non-text binary files.
​Multi-threading: Self-destruct timers run as daemon threads, allowing the main script to continue functioning while the countdown progresses.





    ​Disclaimer: This tool is for educational and personal security use only. The author is not responsible for data loss resulting from the use of Scorched Earth or lost encryption keys.








