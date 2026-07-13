import flet as ft

def caesar_cipher(text, shift, mode="encrypt"):
    """Encrypts or decrypts text using a Caesar substitution cipher."""
    result = ""
    
    # Reverse the shift for decryption
    if mode == "decrypt":
        shift = -shift

    for char in text:
        if char.isalpha():
            # Determine if the character is uppercase or lowercase
            ascii_offset = 65 if char.isupper() else 97
            
            # Apply the shift and wrap around the alphabet using modulo 26
            new_char = chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
            result += new_char
        else:
            # Leave numbers, punctuation, and spaces as they are
            result += char
            
    return result

def main(page: ft.Page):
    # Window configuration
    page.title = "Substitution Cipher Tool"
    page.window_width = 500
    page.window_height = 550
    page.theme_mode = "light"  # Can be changed to "dark"
    page.padding = 20

    # UI Components
    title_text = ft.Text("Classical Substitution Cipher", size=24, weight=ft.FontWeight.BOLD)
    
    text_input = ft.TextField(
        label="Enter your message", 
        multiline=True, 
        min_lines=3, 
        max_lines=5
    )
    
    shift_input = ft.TextField(
        label="Shift Value", 
        value="3", 
        width=150,
        keyboard_type=ft.KeyboardType.NUMBER
    )
    
    text_output = ft.TextField(
        label="Result", 
        multiline=True, 
        min_lines=3, 
        max_lines=5, 
        read_only=True
    )
    
    # FIX: Changed ft.colors to ft.Colors
    error_text = ft.Text(color=ft.Colors.RED_600)

    # Button Event Handler
    def process_text(e, mode):
        error_text.value = ""  # Clear previous errors
        text = text_input.value.strip()
        
        if not text:
            error_text.value = "Error: Please enter a message."
            page.update()
            return
            
        try:
            shift = int(shift_input.value)
        except ValueError:
            error_text.value = "Error: Shift value must be a valid integer."
            page.update()
            return
            
        # Perform the encryption/decryption
        result = caesar_cipher(text, shift, mode)
        
        # Display the result
        text_output.value = result
        page.update()

    # Buttons
    # FIX: Changed ft.colors to ft.Colors
    encrypt_btn = ft.ElevatedButton(
        text="Encrypt", 
        bgcolor=ft.Colors.GREEN_600, 
        color=ft.Colors.WHITE,
        on_click=lambda e: process_text(e, "encrypt")
    )
    
    decrypt_btn = ft.ElevatedButton(
        text="Decrypt", 
        bgcolor=ft.Colors.BLUE_600, 
        color=ft.Colors.WHITE,
        on_click=lambda e: process_text(e, "decrypt")
    )

    # Add all components to the page
    page.add(
        title_text,
        text_input,
        shift_input,
        ft.Row([encrypt_btn, decrypt_btn]),
        error_text,
        text_output
    )

# Start the Flet application
if __name__ == "__main__":
    ft.app(target=main)
