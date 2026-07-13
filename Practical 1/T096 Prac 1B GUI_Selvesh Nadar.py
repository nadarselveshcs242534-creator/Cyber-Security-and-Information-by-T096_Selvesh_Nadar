import flet as ft

def rail_fence_encrypt(text, rails):
    if rails <= 1 or rails >= len(text):
        return text
    
    fence = [[] for _ in range(rails)]
    rail = 0
    direction = 1
    
    for char in text:
        fence[rail].append(char)
        rail += direction
        if rail == rails - 1 or rail == 0:
            direction *= -1
            
    return "".join("".join(r) for r in fence)

def rail_fence_decrypt(text, rails):
    if rails <= 1 or rails >= len(text):
        return text
        
    fence = [['' for _ in range(len(text))] for _ in range(rails)]
    rail = 0
    direction = 1
    
    for i in range(len(text)):
        fence[rail][i] = '*'
        rail += direction
        if rail == rails - 1 or rail == 0:
            direction *= -1
            
    index = 0
    for r in range(rails):
        for c in range(len(text)):
            if fence[r][c] == '*' and index < len(text):
                fence[r][c] = text[index]
                index += 1
                
    result = []
    rail = 0
    direction = 1
    for i in range(len(text)):
        result.append(fence[rail][i])
        rail += direction
        if rail == rails - 1 or rail == 0:
            direction *= -1
            
    return "".join(result)

def main(page: ft.Page):
    # Window configuration
    page.title = "Transposition Cipher Tool"
    page.window_width = 500
    page.window_height = 550
    page.theme_mode = "light"
    page.padding = 20

    # UI Components
    title_text = ft.Text("Rail Fence Transposition", size=24, weight=ft.FontWeight.BOLD)
    
    text_input = ft.TextField(
        label="Enter your message", 
        multiline=True, 
        min_lines=3, 
        max_lines=5
    )
    
    rails_input = ft.TextField(
        label="Number of Rails", 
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
    
    error_text = ft.Text(color=ft.Colors.RED_600)

    # Button Event Handler
    def process_text(e, mode):
        error_text.value = ""  # Clear previous errors
        text = text_input.value
        
        if not text:
            error_text.value = "Error: Please enter a message."
            page.update()
            return
            
        try:
            rails = int(rails_input.value)
        except ValueError:
            error_text.value = "Error: Number of rails must be a valid integer."
            page.update()
            return
            
        # Perform the encryption/decryption
        if mode == "encrypt":
            result = rail_fence_encrypt(text, rails)
        else:
            result = rail_fence_decrypt(text, rails)
        
        # Display the result
        text_output.value = result
        page.update()

    # Buttons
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
        rails_input,
        ft.Row([encrypt_btn, decrypt_btn]),
        error_text,
        text_output
    )

# Start the Flet application
if __name__ == "__main__":
    ft.app(target=main)
