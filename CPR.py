import os, json, base64, sqlite3
import win32crypt
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

# CHANGE THIS PATH TO YOUR USER DATA FOLDER PATH
USER_DATA = r"D:\\Before-format\\take me to edge\\Edge\\User Data"

LOGIN_DB = os.path.join(USER_DATA, "Default", "Login Data")
LOCAL_STATE = os.path.join(USER_DATA, "Local State")

def get_master_key():
    with open(LOCAL_STATE, "r", encoding="utf-8") as f:
        local_state = json.load(f)

    encrypted_key = base64.b64decode(
        local_state["os_crypt"]["encrypted_key"]
    )[5:]

    return win32crypt.CryptUnprotectData(
        encrypted_key, None, None, None, 0
    )[1]

def decrypt_password(encrypted, key):
    print(f"DEBUG - First 5 bytes: {encrypted[:5]}")
    
    # v10 format after Chrome 80+Chromium- AES-GCM
    if encrypted[:3] == b"v10":
        iv = encrypted[3:15]
        payload = encrypted[15:-16]
        tag = encrypted[-16:]
        
        cipher = Cipher(algorithms.AES(key), modes.GCM(iv, tag))
        decryptor = cipher.decryptor()
        return decryptor.update(payload) + decryptor.finalize()
    
    # Old DPAPI format before Chrome 80-Edge Legacy
    elif len(encrypted) > 0:
        try:
            return win32crypt.CryptUnprotectData(encrypted, None, None, None, 0)[1]
        except:
            return b"DPAPI_FAILED"
    
    return b""

master_key = get_master_key()

conn = sqlite3.connect(LOGIN_DB)
cursor = conn.cursor()

cursor.execute("SELECT origin_url, username_value, password_value FROM logins")


for url, user, pwd in cursor.fetchall():
    try:
        password = decrypt_password(pwd, master_key).decode('utf-8')
    except:
        password = "DECODE_FAILED"

    # Print with proper newlines and formatting
    print("URL: " + url)
    print("USERNAME: " + user)
    print("PASSWORD: " + password)
    print("-" * 50)

conn.close()
