import tkinter as tk
from tkinter import messagebox
import base64
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes

class RSASignatureApp:
    def __init__(self, root):
        self.root = root
        self.root.title("RSA Digital Signature Tool")
        self.root.geometry("550x700")
        self.root.configure(padx=20, pady=20)

        # Cryptography State Variables
        self.private_key = None
        self.public_key = None
        self.raw_signature = None

        self.setup_ui()

    def setup_ui(self):
        # --- 1. Key Generation Section ---
        key_frame = tk.LabelFrame(self.root, text=" 1. Key Generation ", padx=10, pady=10)
        key_frame.pack(fill="x", pady=(0, 15))

        self.btn_generate = tk.Button(key_frame, text="Generate RSA Keys", command=self.generate_keys, bg="#e0e0e0")
        self.btn_generate.pack(side="left")

        self.lbl_key_status = tk.Label(key_frame, text="❌ No keys generated yet", fg="red")
        self.lbl_key_status.pack(side="left", padx=10)

        # --- 2. Signing Section ---
        sign_frame = tk.LabelFrame(self.root, text=" 2. Sign a Message ", padx=10, pady=10)
        sign_frame.pack(fill="x", pady=(0, 15))

        tk.Label(sign_frame, text="Original Message:").pack(anchor="w")
        self.txt_message_to_sign = tk.Text(sign_frame, height=4, width=50)
        self.txt_message_to_sign.pack(pady=5)

        self.btn_sign = tk.Button(sign_frame, text="Sign Message", command=self.sign_message, bg="#e0e0e0")
        self.btn_sign.pack(pady=5)

        tk.Label(sign_frame, text="Generated Signature (Base64):").pack(anchor="w")
        self.txt_signature = tk.Text(sign_frame, height=4, width=50, state="disabled", bg="#f0f0f0")
        self.txt_signature.pack(pady=5)

        # --- 3. Verification Section ---
        verify_frame = tk.LabelFrame(self.root, text=" 3. Verify Signature ", padx=10, pady=10)
        verify_frame.pack(fill="x", pady=(0, 15))

        tk.Label(verify_frame, text="Message to Verify (tamper here to test):").pack(anchor="w")
        self.txt_message_to_verify = tk.Text(verify_frame, height=4, width=50)
        self.txt_message_to_verify.pack(pady=5)

        self.btn_verify = tk.Button(verify_frame, text="Verify Message", command=self.verify_message, bg="#e0e0e0")
        self.btn_verify.pack(pady=5)

        self.lbl_verify_result = tk.Label(verify_frame, text="", font=("Helvetica", 12, "bold"))
        self.lbl_verify_result.pack(pady=10)

    # ==========================================
    # Cryptographic Functions
    # ==========================================
    def generate_keys(self):
        """Generates RSA key pair and updates UI."""
        self.lbl_key_status.config(text="Generating...", fg="black")
        self.root.update()

        self.private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048,
        )
        self.public_key = self.private_key.public_key()
        
        self.lbl_key_status.config(text="✅ Keys generated successfully", fg="green")
        messagebox.showinfo("Success", "2048-bit RSA Key Pair Generated!")

    def sign_message(self):
        """Reads the message, signs it, and displays the signature."""
        if not self.private_key:
            messagebox.showwarning("Missing Keys", "Please generate keys first!")
            return

        message = self.txt_message_to_sign.get("1.0", tk.END).strip()
        if not message:
            messagebox.showwarning("Missing Text", "Please enter a message to sign.")
            return

        # Encode message to bytes and sign
        message_bytes = message.encode('utf-8')
        self.raw_signature = self.private_key.sign(
            message_bytes,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )

        # Convert signature to Base64 for display
        b64_signature = base64.b64encode(self.raw_signature).decode('utf-8')

        # Enable text box, update it, disable it again (read-only)
        self.txt_signature.config(state="normal")
        self.txt_signature.delete("1.0", tk.END)
        self.txt_signature.insert(tk.END, b64_signature)
        self.txt_signature.config(state="disabled")

        # Automatically copy the original text to the verify box for convenience
        self.txt_message_to_verify.delete("1.0", tk.END)
        self.txt_message_to_verify.insert(tk.END, message)
        
        self.lbl_verify_result.config(text="") # Clear previous verify result

    def verify_message(self):
        """Verifies the signature against the message in the verify text box."""
        if not self.public_key or not self.raw_signature:
            messagebox.showwarning("Missing Data", "Please generate keys and sign a message first!")
            return

        message_to_verify = self.txt_message_to_verify.get("1.0", tk.END).strip()
        message_bytes = message_to_verify.encode('utf-8')

        try:
            self.public_key.verify(
                self.raw_signature,
                message_bytes,
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA256()
            )
            # If we get here, verification passed
            self.lbl_verify_result.config(text="✅ VALID - The message is authentic!", fg="green")
        except Exception:
            # If verification fails, cryptography raises an exception
            self.lbl_verify_result.config(text="❌ INVALID - The message was tampered with!", fg="red")

if __name__ == "__main__":
    # Initialize and run the Tkinter application
    root = tk.Tk()
    app = RSASignatureApp(root)
    root.mainloop()
