import tkinter as tk
from tkinter import messagebox
import random

# Standard small primes for demonstration (so they fit on screen)
P_PRIME = 999959 
G_BASE = 2

class DiffieHellmanApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Diffie-Hellman Key Exchange")
        self.root.geometry("600x550")
        self.root.configure(padx=20, pady=10)

        # State Variables
        self.alice_private = None
        self.alice_public = None
        self.bob_private = None
        self.bob_public = None

        self.setup_ui()

    def setup_ui(self):
        # --- Shared Network Parameters ---
        param_frame = tk.LabelFrame(self.root, text=" Shared Public Parameters (The Insecure Network) ", padx=10, pady=10)
        param_frame.pack(fill="x", pady=10)

        tk.Label(param_frame, text=f"Prime Number (p): {P_PRIME}", font=("Helvetica", 10, "bold")).pack()
        tk.Label(param_frame, text=f"Generator Base (g): {G_BASE}", font=("Helvetica", 10, "bold")).pack()

        # --- Frames for Alice and Bob ---
        entity_frame = tk.Frame(self.root)
        entity_frame.pack(fill="x", pady=10)

        # ALICE (Left side)
        alice_frame = tk.LabelFrame(entity_frame, text=" 👩 Alice's Computer ", padx=10, pady=10, bg="#e6f2ff")
        alice_frame.pack(side="left", fill="both", expand=True, padx=(0, 5))

        self.btn_alice_gen = tk.Button(alice_frame, text="1. Generate Private Key (a)", command=self.gen_alice_keys)
        self.btn_alice_gen.pack(pady=5)

        self.lbl_alice_priv = tk.Label(alice_frame, text="Private (a): ???", bg="#e6f2ff", fg="red")
        self.lbl_alice_priv.pack()

        self.lbl_alice_pub = tk.Label(alice_frame, text="Public (A): ???", bg="#e6f2ff", fg="blue")
        self.lbl_alice_pub.pack(pady=5)

        # BOB (Right side)
        bob_frame = tk.LabelFrame(entity_frame, text=" 👨 Bob's Computer ", padx=10, pady=10, bg="#ffe6e6")
        bob_frame.pack(side="right", fill="both", expand=True, padx=(5, 0))

        self.btn_bob_gen = tk.Button(bob_frame, text="2. Generate Private Key (b)", command=self.gen_bob_keys)
        self.btn_bob_gen.pack(pady=5)

        self.lbl_bob_priv = tk.Label(bob_frame, text="Private (b): ???", bg="#ffe6e6", fg="red")
        self.lbl_bob_priv.pack()

        self.lbl_bob_pub = tk.Label(bob_frame, text="Public (B): ???", bg="#ffe6e6", fg="blue")
        self.lbl_bob_pub.pack(pady=5)

        # --- Key Exchange Section ---
        exchange_frame = tk.LabelFrame(self.root, text=" 3. Intercept & Exchange ", padx=10, pady=10)
        exchange_frame.pack(fill="x", pady=10)

        self.btn_exchange = tk.Button(exchange_frame, text="Exchange Public Keys & Compute Shared Secret", command=self.compute_secrets, bg="#d9f2d9", font=("Helvetica", 10, "bold"))
        self.btn_exchange.pack(pady=10)

        self.lbl_alice_secret = tk.Label(exchange_frame, text="Alice's Computed Secret: ???", font=("Courier", 11))
        self.lbl_alice_secret.pack(anchor="w")

        self.lbl_bob_secret = tk.Label(exchange_frame, text="Bob's Computed Secret:   ???", font=("Courier", 11))
        self.lbl_bob_secret.pack(anchor="w")
        
        self.lbl_result = tk.Label(self.root, text="", font=("Helvetica", 14, "bold"))
        self.lbl_result.pack(pady=10)

    # --- Logic ---
    def gen_alice_keys(self):
        self.alice_private = random.randint(100, P_PRIME - 1)
        self.alice_public = pow(G_BASE, self.alice_private, P_PRIME)
        
        self.lbl_alice_priv.config(text=f"Private (a): {self.alice_private}")
        self.lbl_alice_pub.config(text=f"Public (A): {self.alice_public}")
        self.reset_results()

    def gen_bob_keys(self):
        self.bob_private = random.randint(100, P_PRIME - 1)
        self.bob_public = pow(G_BASE, self.bob_private, P_PRIME)
        
        self.lbl_bob_priv.config(text=f"Private (b): {self.bob_private}")
        self.lbl_bob_pub.config(text=f"Public (B): {self.bob_public}")
        self.reset_results()

    def compute_secrets(self):
        if not self.alice_public or not self.bob_public:
            messagebox.showwarning("Incomplete", "Both Alice and Bob must generate their keys first!")
            return

        # The core DH Math
        # Alice calculates using BOB'S public key and ALICE'S private key
        alice_shared_secret = pow(self.bob_public, self.alice_private, P_PRIME)
        
        # Bob calculates using ALICE'S public key and BOB'S private key
        bob_shared_secret = pow(self.alice_public, self.bob_private, P_PRIME)

        # Update UI
        self.lbl_alice_secret.config(text=f"Alice's Computed Secret: {alice_shared_secret}")
        self.lbl_bob_secret.config(text=f"Bob's Computed Secret:   {bob_shared_secret}")

        if alice_shared_secret == bob_shared_secret:
            self.lbl_result.config(text="✅ Match! Secure channel established.", fg="green")
        else:
            self.lbl_result.config(text="❌ Error! Secrets do not match.", fg="red")

    def reset_results(self):
        self.lbl_alice_secret.config(text="Alice's Computed Secret: ???")
        self.lbl_bob_secret.config(text="Bob's Computed Secret:   ???")
        self.lbl_result.config(text="")

if __name__ == "__main__":
    root = tk.Tk()
    app = DiffieHellmanApp(root)
    root.mainloop()
