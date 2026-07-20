import tkinter as tk
from tkinter import messagebox
import ast
import random

# ==========================================
# CORE RSA MATHEMATICAL LOGIC
# ==========================================
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def extended_gcd(a, b):
    if a == 0:
        return (b, 0, 1)
    else:
        g, y, x = extended_gcd(b % a, a)
        return (g, x - (b // a) * y, y)

def mod_inverse(e, phi):
    g, x, y = extended_gcd(e, phi)
    if g != 1:
        raise Exception('Modular inverse does not exist')
    else:
        return x % phi

def is_prime(num):
    if num <= 1: return False
    if num <= 3: return True
    if num % 2 == 0 or num % 3 == 0: return False
    i = 5
    while i * i <= num:
        if num % i == 0 or num % (i + 2) == 0:
            return False
        i += 6
    return True

def generate_prime(min_val, max_val):
    prime = random.randint(min_val, max_val)
    while not is_prime(prime):
        prime = random.randint(min_val, max_val)
    return prime

def generate_keypair():
    p = generate_prime(1000, 5000)
    q = generate_prime(1000, 5000)
    while p == q:
        q = generate_prime(1000, 5000)

    n = p * q
    phi = (p - 1) * (q - 1)

    e = random.randrange(1, phi)
    g = gcd(e, phi)
    while g != 1:
        e = random.randrange(1, phi)
        g = gcd(e, phi)

    d = mod_inverse(e, phi)
    return ((e, n), (d, n))

def encrypt(pk, plaintext):
    key, n = pk
    return [pow(ord(char), key, n) for char in plaintext]

def decrypt(pk, ciphertext):
    key, n = pk
    plain = [chr(pow(char, key, n)) for char in ciphertext]
    return ''.join(plain)

# ==========================================
# TKINTER GUI LOGIC
# ==========================================
class RSAApp:
    def __init__(self, root):
        self.root = root
        self.root.title("RSA Cryptography App")
        self.root.geometry("600x750")
        self.root.configure(padx=20, pady=20)
        
        self.public_key = None
        self.private_key = None
        
        # --- TITLE ---
        lbl_title = tk.Label(root, text="RSA Algorithm Implementation", font=("Helvetica", 18, "bold"))
        lbl_title.pack(pady=(0, 20))
        
        # --- 1. KEY GENERATION ---
        frame_keys = tk.LabelFrame(root, text=" 1. Key Generation ", font=("Helvetica", 12, "bold"), padx=10, pady=10)
        frame_keys.pack(fill="x", pady=10)
        
        btn_gen = tk.Button(frame_keys, text="Generate Key Pair", font=("Helvetica", 10), command=self.gen_keys, bg="#e0e0e0")
        btn_gen.pack(pady=5)
        
        self.lbl_pub = tk.Label(frame_keys, text="Public Key: Not generated", fg="blue", font=("Helvetica", 10))
        self.lbl_pub.pack()
        
        self.lbl_priv = tk.Label(frame_keys, text="Private Key: Not generated", fg="red", font=("Helvetica", 10))
        self.lbl_priv.pack()
        
        # --- 2. ENCRYPTION ---
        frame_enc = tk.LabelFrame(root, text=" 2. Encryption ", font=("Helvetica", 12, "bold"), padx=10, pady=10)
        frame_enc.pack(fill="x", pady=10)
        
        tk.Label(frame_enc, text="Enter Message to Encrypt:").pack(anchor="w")
        self.txt_input = tk.Text(frame_enc, height=3, width=60)
        self.txt_input.pack(pady=5)
        
        btn_enc = tk.Button(frame_enc, text="Encrypt Message", font=("Helvetica", 10), command=self.do_encrypt, bg="#e0e0e0")
        btn_enc.pack(pady=5)
        
        tk.Label(frame_enc, text="Ciphertext (List of Integers):").pack(anchor="w")
        self.txt_cipher = tk.Text(frame_enc, height=4, width=60)
        self.txt_cipher.pack(pady=5)
        
        # --- 3. DECRYPTION ---
        frame_dec = tk.LabelFrame(root, text=" 3. Decryption ", font=("Helvetica", 12, "bold"), padx=10, pady=10)
        frame_dec.pack(fill="x", pady=10)
        
        btn_dec = tk.Button(frame_dec, text="Decrypt Message", font=("Helvetica", 10), command=self.do_decrypt, bg="#e0e0e0")
        btn_dec.pack(pady=5)
        
        tk.Label(frame_dec, text="Decrypted Message:").pack(anchor="w")
        self.txt_decrypted = tk.Text(frame_dec, height=3, width=60)
        self.txt_decrypted.pack(pady=5)

    def gen_keys(self):
        self.public_key, self.private_key = generate_keypair()
        self.lbl_pub.config(text=f"Public Key (e, n): {self.public_key}")
        self.lbl_priv.config(text=f"Private Key (d, n): {self.private_key}")
        messagebox.showinfo("Success", "RSA Keys Generated Successfully!")

    def do_encrypt(self):
        if not self.public_key:
            messagebox.showerror("Error", "Please generate keys first!")
            return
        
        message = self.txt_input.get("1.0", tk.END).strip()
        if not message:
            messagebox.showwarning("Warning", "Please enter a message to encrypt.")
            return
        
        encrypted = encrypt(self.public_key, message)
        
        self.txt_cipher.delete("1.0", tk.END)
        self.txt_cipher.insert(tk.END, str(encrypted))

    def do_decrypt(self):
        if not self.private_key:
            messagebox.showerror("Error", "Please generate keys first!")
            return
        
        cipher_text_str = self.txt_cipher.get("1.0", tk.END).strip()
        if not cipher_text_str:
            messagebox.showwarning("Warning", "No ciphertext found to decrypt.")
            return
        
        try:
            # Safely evaluate the string representation of the list back into a Python list
            cipher_list = ast.literal_eval(cipher_text_str)
            decrypted = decrypt(self.private_key, cipher_list)
            
            self.txt_decrypted.delete("1.0", tk.END)
            self.txt_decrypted.insert(tk.END, decrypted)
        except Exception as e:
            messagebox.showerror("Error", f"Decryption failed.\nMake sure the ciphertext is a valid list of integers.\n\nDetails: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = RSAApp(root)
    root.mainloop()
