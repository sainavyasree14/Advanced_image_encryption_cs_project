import tkinter as tk
from tkinter import filedialog, messagebox
from cryptography.fernet import Fernet
import base64
import hashlib
import os

# 🔑 Convert password → key
def generate_key(password):
    return base64.urlsafe_b64encode(hashlib.sha256(password.encode()).digest())

# 📂 Browse file
def browse_file():
    file_path = filedialog.askopenfilename()
    filepath_entry.delete(0, tk.END)
    filepath_entry.insert(0, file_path)

# 🔒 Encrypt
def encrypt_file():
    filepath = filepath_entry.get()
    password = password_entry.get()

    if not filepath or not password:
        messagebox.showerror("Error", "Select file and enter password")
        return

    key = generate_key(password)
    fernet = Fernet(key)

    with open(filepath, 'rb') as file:
        data = file.read()

    encrypted = fernet.encrypt(data)

    new_file = filepath + ".enc"

    with open(new_file, 'wb') as file:
        file.write(encrypted)

    messagebox.showinfo("Success", "File Encrypted!")

# 🔓 Decrypt
def decrypt_file():
    filepath = filepath_entry.get()
    password = password_entry.get()

    if not filepath or not password:
        messagebox.showerror("Error", "Select file and enter password")
        return

    key = generate_key(password)
    fernet = Fernet(key)

    try:
        with open(filepath, 'rb') as file:
            data = file.read()

        decrypted = fernet.decrypt(data)

        new_file = filepath.replace(".enc", "_decrypted")

        with open(new_file, 'wb') as file:
            file.write(decrypted)

        messagebox.showinfo("Success", "File Decrypted!")

    except:
        messagebox.showerror("Error", "Wrong Password!")

# 🖥️ GUI
root = tk.Tk()
root.title("AES File Encryption Tool")
root.geometry("400x250")

tk.Label(root, text="Select File").pack()
filepath_entry = tk.Entry(root, width=40)
filepath_entry.pack()

tk.Button(root, text="Browse", command=browse_file).pack(pady=5)

tk.Label(root, text="Enter Password").pack()
password_entry = tk.Entry(root, show="*", width=40)
password_entry.pack()

tk.Button(root, text="Encrypt", command=encrypt_file).pack(pady=10)
tk.Button(root, text="Decrypt", command=decrypt_file).pack(pady=5)

root.mainloop()
