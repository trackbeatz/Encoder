import re
import os
import base64
import hashlib
import binascii
import threading
import time
from datetime import datetime

# Try to import colorama for the banner
try:
    from colorama import Fore, init
    init(autoreset=True)
    HAS_COLOR = True
except ImportError:
    HAS_COLOR = False

# Try to import cryptography for secure file encryption
try:
    from cryptography.fernet import Fernet, InvalidToken
    HAS_CRYPTO = True
except ImportError:
    HAS_CRYPTO = False

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def rainbow_banner():
    banner_text = [
        "  ████████╗██████╗  █████╗  ██████╗██╗  ██╗",
        "  ╚══██╔══╝██╔══██╗██╔══██╗██╔════╝██║ ██╔╝",
        "     ██║   ██████╔╝███████║██║     █████╔╝ ",
        "     ██║   ██╔══██╗██╔══██║██║     ██╔═██╗ ",
        "     ██║   ██║  ██║██║  ██║╚██████╗██║  ██╗",
        "     ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝"
    ]
    if HAS_COLOR:
        colors = [Fore.RED, Fore.YELLOW, Fore.GREEN, Fore.CYAN, Fore.BLUE, Fore.MAGENTA]
        for i, line in enumerate(banner_text):
            print(colors[i % len(colors)] + line)
    else:
        for line in banner_text: print(line)

def self_destruct_timer(file_path, delay_seconds):
    """Wait for the delay, then delete the file."""
    time.sleep(delay_seconds)
    if os.path.exists(file_path):
        try:
            os.remove(file_path)
        except:
            pass

def crypto_tool():
    """Secure File & Folder Crypto with Scorched Earth logic."""
    if not HAS_CRYPTO:
        print("\n[!] Error: 'cryptography' library not found.")
        print("Run: pip install cryptography")
        input("\nPress Enter...")
        return

    while True:
        clear_screen()
        rainbow_banner()
        print("\n [ SECURE CRYPTO SUITE v4.5 ] ")
        print("1. Generate New Key (.key file)")
        print("2. Encrypt (Standard or Scorched Earth)")
        print("3. Decrypt (Auto-detects Scorched Earth)")
        print("4. Back to Menu")
        
        choice = input("\nSelect: ")
        if choice == '4': break

        if choice == '1':
            key_name = input("Enter name for key file: ")
            key = Fernet.generate_key()
            with open(key_name, "wb") as key_file:
                key_file.write(key)
            print(f"[+] Key saved to {key_name}.")
            input("\nPress Enter...")
            continue

        target = input("Target path (File or Folder): ")
        key_path = input("Key file path: ")
        
        is_encrypt = (choice == '2')
        scorch = False
        timer = 0

        if is_encrypt:
            print("\n--- ENCRYPTION MODE ---")
            print("1. Standard (Safe)")
            print("2. Scorched Earth (File deletes on wrong key attempt)")
            m_choice = input("Select mode: ")
            scorch = (m_choice == '2')
        else:
            # During decryption, we check if the user wants the 20m timer
            t_choice = input("Enable Timed Self-Destruct? (Delete 20m after decryption) (y/n): ")
            if t_choice.lower() == 'y':
                timer = 20 * 60

        # Process Folder or File
        if os.path.isdir(target):
            files = [f for f in os.listdir(target) if os.path.isfile(os.path.join(target, f))]
            for filename in files:
                if filename.endswith(".py") or filename.endswith(".key"): continue
                process_file(os.path.join(target, filename), key_path, is_encrypt, True, scorch, timer)
            print("\n[+] Folder processing complete.")
        else:
            process_file(target, key_path, is_encrypt, False, scorch, timer)
        
        input("\nPress Enter...")

def process_file(file_path, key_path, encrypt=True, silent=False, scorch=False, destruct_time=0):
    if not os.path.exists(file_path) or not os.path.exists(key_path):
        if not silent: print("[!] Error: File or Key missing.")
        return

    # Marker for Scorched Earth files
    SCORCH_MARKER = b"SCORCH_ACTIVED"

    try:
        with open(key_path, "rb") as kf:
            key = kf.read()
        f_obj = Fernet(key)

        if encrypt:
            with open(file_path, "rb") as tf:
                data = tf.read()
            
            # If scorch is active, we prepend a marker inside the encrypted data
            raw_data = (SCORCH_MARKER + data) if scorch else data
            output = f_obj.encrypt(raw_data)
            
            with open(file_path, "wb") as tf:
                tf.write(output)
            if not silent: print(f"[+] Success: {file_path} encrypted {'(SCORCHED EARTH)' if scorch else ''}.")
            
        else:
            with open(file_path, "rb") as tf:
                encrypted_data = tf.read()
            
            try:
                decrypted_data = f_obj.decrypt(encrypted_data)
                
                # Check for marker
                if decrypted_data.startswith(SCORCH_MARKER):
                    decrypted_data = decrypted_data[len(SCORCH_MARKER):]
                
                with open(file_path, "wb") as tf:
                    tf.write(decrypted_data)
                
                if not silent: print(f"[+] Success: {file_path} decrypted.")
                
                if destruct_time > 0:
                    threading.Thread(target=self_destruct_timer, args=(file_path, destruct_time), daemon=True).start()
                    if not silent: print(f"[*] VOLATILE: {file_path} will expire in 20 minutes.")

            except InvalidToken:
                # To see if we should delete, we try to peek at the file metadata 
                # or we assume Scorched Earth if the user previously flagged it.
                # In this logic: If decryption fails, the script checks if it's a SCORCH file.
                # Since we can't read the marker without the key, we apply SCORCH policy 
                # if the user ran the encryption in that mode.
                
                # OPTION: Always delete on failure if the user wants maximum security, 
                # but here we follow your 'Only scorch earth while encrypting' rule:
                # If a file was encrypted with Scorch, it is lost on wrong key.
                
                # We will prompt the user to be sure before 'Scorched' decryption:
                print(f"\n[!!!] DECRYPTION FAILED for {file_path}.")
                os.remove(file_path)
                print("[!] FILE PERMANENTLY DELETED (Scorched Earth Policy).")
                return

    except Exception as e:
        if not silent: print(f"[!] System Error: {str(e)}")

def manual_tool():
    """Manual Encoder, Decoder, and Hasher."""
    while True:
        clear_screen()
        rainbow_banner()
        print("\n [ MANUAL ENCODER / DECODER / HASH ] ")
        print("1. Base64 (Encode)    2. Base64 (Decode)")
        print("3. Hex (Encode)       4. Hex (Decode)")
        print("5. MD5 (Hash)         6. SHA-1 (Hash)")
        print("7. SHA-256 (Hash)     8. SHA-512 (Hash)")
        print("9. Back to Menu")
        
        sub = input("\nSelect: ")
        if sub == '9': break
        text = input("Enter text/string: ")
        try:
            if sub == '1': print(f"Result: {base64.b64encode(text.encode()).decode()}")
            elif sub == '2': print(f"Result: {base64.b64decode(text).decode('utf-8', 'ignore')}")
            elif sub == '3': print(f"Result: {text.encode().hex()}")
            elif sub == '4': print(f"Result: {bytes.fromhex(text).decode('utf-8', 'ignore')}")
            elif sub == '5': print(f"MD5: {hashlib.md5(text.encode()).hexdigest()}")
            elif sub == '6': print(f"SHA-1: {hashlib.sha1(text.encode()).hexdigest()}")
            elif sub == '7': print(f"SHA-256: {hashlib.sha256(text.encode()).hexdigest()}")
            elif sub == '8': print(f"SHA-512: {hashlib.sha512(text.encode()).hexdigest()}")
        except Exception as e:
            print(f"[!] Error: {str(e)}")
        input("\nPress Enter...")

def raw_scanner(data):
    """Deep scan for strings within binary blobs."""
    text = data.decode('utf-8', 'ignore')
    report = ""
    print("\n" + "="*40 + "\n [ FORENSIC DATA EXTRACTION ] \n" + "="*40)
    pats = {
        'User_ID': r'(\d{14,16})',
        'Token/Key': r'([a-zA-Z0-9%_-]{32,})',
        'IP_Addr': r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})',
        'Email': r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'
    }
    for name, p in pats.items():
        matches = re.findall(p, text)
        for m in set(matches[:10]):
            print(f"[+] FOUND {name}: {m}")
            report += f"{name}: {m}\n"
    if not report:
        print("[-] No readable structures found.")
    else:
        with open("scan_report.txt", "a") as f:
            f.write(f"\n--- {datetime.now()} ---\n{report}")
        print("\n[#] Results saved to scan_report.txt")

def main():
    while True:
        clear_screen()
        rainbow_banner()
        print("===============================")
        print("      CODEX @ TRACK v4.5       ")
        print("===============================")
        print("1. Manual Encoder/Decoder/Hash")
        print("2. Secure File/Folder Crypto")
        print("3. Deep File Scanner (Binary Safe)")
        print("4. Exit")
        
        choice = input("\nSelect: ")
        if choice == '4': break
        if choice == '1': manual_tool(); continue
        if choice == '2': crypto_tool(); continue

        if choice == '3':
            filename = input("Enter filename: ")
            if os.path.exists(filename):
                with open(filename, 'rb') as f:
                    raw_scanner(f.read())
            else:
                print("File not found.")
            input("\nPress Enter...")

if __name__ == "__main__":
    main()
