
import tkinter as tk
from tkinter import filedialog, messagebox
from cryptography.fernet import Fernet
import base64
import hashlib
import os

# Generate key from password
def generate_key(password):
    return base64.urlsafe_b64encode(
        hashlib.sha256(password.encode()).digest()
    )

# Browse file
def browse_file():
    file_path = filedialog.askopenfilename()
    filepath_entry.delete(0, tk.END)
    filepath_entry.insert(0, file_path)

# Encrypt file
def encrypt_file():
    filepath = filepath_entry.get()
    password = password_entry.get()

    if not filepath or not password:
        messagebox.showerror("Error", "Select file and enter password")
        return

    try:
        key = generate_key(password)
        fernet = Fernet(key)

        with open(filepath, 'rb') as file:
            data = file.read()

        encrypted = fernet.encrypt(data)

        encrypted_file = filepath + ".enc"

        with open(encrypted_file, 'wb') as file:
            file.write(encrypted)

        messagebox.showinfo(
            "Success",
            f"File Encrypted Successfully!\nSaved as:\n{encrypted_file}"
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))

# Decrypt file
def decrypt_file():
    filepath = filepath_entry.get()
    password = password_entry.get()

    if not filepath or not password:
        messagebox.showerror("Error", "Select file and enter password")
        return

    try:
        key = generate_key(password)
        fernet = Fernet(key)

        with open(filepath, 'rb') as file:
            data = file.read()

        decrypted = fernet.decrypt(data)

        # Remove .enc extension
        original_file = filepath[:-4]

        # Create filename with original extension preserved
        name, ext = os.path.splitext(original_file)
        decrypted_file = name + "_decrypted" + ext

        with open(decrypted_file, 'wb') as file:
            file.write(decrypted)

        messagebox.showinfo(
            "Success",
            f"File Decrypted Successfully!\nSaved as:\n{decrypted_file}"
        )

    except Exception:
        messagebox.showerror(
            "Error",
            "Wrong Password or Invalid Encrypted File!"
        )

# GUI Window
root = tk.Tk()
root.title("AES File Encryption Tool")
root.geometry("450x250")
root.resizable(False, False)

# File Selection
tk.Label(root, text="Select File").pack(pady=5)

filepath_entry = tk.Entry(root, width=50)
filepath_entry.pack()

tk.Button(
    root,
    text="Browse",
    command=browse_file
).pack(pady=5)

# Password
tk.Label(root, text="Enter Password").pack(pady=5)

password_entry = tk.Entry(
    root,
    show="*",
    width=50
)
password_entry.pack()

# Buttons
tk.Button(
    root,
    text="Encrypt",
    command=encrypt_file
).pack(pady=10)

tk.Button(
    root,
    text="Decrypt",
    command=decrypt_file
).pack()

root.mainloop()

