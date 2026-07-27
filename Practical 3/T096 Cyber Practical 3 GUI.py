import hashlib
import flet as ft


def user_defined_hmac(key: bytes, message: bytes) -> str:
    block_size = 64

    if len(key) > block_size:
        key = hashlib.sha256(key).digest()
    if len(key) < block_size:
        key = key.ljust(block_size, b"\x00")

    ipad = bytes([0x36] * block_size)
    opad = bytes([0x5C] * block_size)

    key_ipad = bytes([k ^ i for k, i in zip(key, ipad)])
    key_opad = bytes([k ^ o for k, o in zip(key, opad)])

    inner_hash = hashlib.sha256(key_ipad + message).digest()
    final_mac = hashlib.sha256(key_opad + inner_hash).hexdigest()

    return final_mac


def user_defined_verify(
    key: bytes, message: bytes, received_mac: str
) -> bool:
    expected_mac = user_defined_hmac(key, message)

    if len(expected_mac) != len(received_mac):
        return False

    result = 0
    for x, y in zip(expected_mac, received_mac):
        result |= ord(x) ^ ord(y)
    return result == 0


def main(page: ft.Page):
    page.title = "CyberSecurity Lab: HMAC-SHA256 Studio"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 30
    page.window_width = 850
    page.window_height = 800
    page.scroll = ft.ScrollMode.AUTO

    header = ft.Row(
        controls=[
            ft.Icon(name=ft.Icons.SECURITY, size=36, color=ft.Colors.CYAN_400),
            ft.Text(
                "HMAC-SHA256 Integrity & Authenticity Studio",
                size=24,
                weight=ft.FontWeight.BOLD,
            ),
        ],
        alignment=ft.MainAxisAlignment.CENTER,
    )

    gen_key = ft.TextField(
        label="Secret Key",
        hint_text="Enter shared secret...",
        prefix_icon=ft.Icons.VPN_KEY,
        border_color=ft.Colors.CYAN_700,
    )
    gen_msg = ft.TextField(
        label="Message Payload",
        hint_text="Enter plaintext message to authenticate...",
        prefix_icon=ft.Icons.MESSAGE,
        multiline=True,
        min_lines=2,
        border_color=ft.Colors.CYAN_700,
    )
    gen_mac_out = ft.TextField(
        label="Generated MAC Tag (Hexadecimal)",
        read_only=True,
        text_style=ft.TextStyle(font_family="Consolas", color=ft.Colors.CYAN_200),
        border_color=ft.Colors.CYAN_900,
    )

    ver_key = ft.TextField(
        label="Key to Verify",
        prefix_icon=ft.Icons.VPN_KEY_OUTLINED,
    )
    ver_msg = ft.TextField(
        label="Message to Verify",
        prefix_icon=ft.Icons.MESSAGE_OUTLINED,
        multiline=True,
        min_lines=2,
    )
    ver_mac = ft.TextField(
        label="MAC Tag to Verify",
        prefix_icon=ft.Icons.FINGERPRINT,
        text_style=ft.TextStyle(font_family="Consolas"),
    )

    status_icon = ft.Icon(name=ft.Icons.HELP_OUTLINE, size=32)
    status_text = ft.Text("Awaiting verification...", size=16, weight=ft.FontWeight.BOLD)
    status_box = ft.Container(
        content=ft.Row([status_icon, status_text], alignment=ft.MainAxisAlignment.CENTER),
        padding=15,
        border_radius=8,
        bgcolor=ft.Colors.GREY_800,
    )

    def on_generate_click(e):
        if not gen_key.value or not gen_msg.value:
            gen_mac_out.value = "Error: Please provide both Secret Key and Message."
            page.update()
            return

        key_bytes = gen_key.value.encode("utf-8")
        msg_bytes = gen_msg.value.encode("utf-8")

        mac_tag = user_defined_hmac(key_bytes, msg_bytes)
        gen_mac_out.value = mac_tag

        ver_key.value = gen_key.value
        ver_msg.value = gen_msg.value
        ver_mac.value = mac_tag

        status_icon.name = ft.Icons.INFO_OUTLINE
        status_icon.color = ft.Colors.BLUE_400
        status_text.value = "Data transferred to verifier. Ready to test!"
        status_box.bgcolor = ft.Colors.BLUE_900

        page.update()

    def on_verify_click(e):
        if not ver_key.value or not ver_msg.value or not ver_mac.value:
            status_icon.name = ft.Icons.WARNING
            status_icon.color = ft.Colors.AMBER_400
            status_text.value = "Please fill in all verification fields!"
            status_box.bgcolor = ft.Colors.AMBER_900
            page.update()
            return

        key_bytes = ver_key.value.encode("utf-8")
        msg_bytes = ver_msg.value.encode("utf-8")
        mac_to_test = ver_mac.value.strip()

        is_valid = user_defined_verify(key_bytes, msg_bytes, mac_to_test)

        if is_valid:
            status_icon.name = ft.Icons.VERIFIED_USER
            status_icon.color = ft.Colors.GREEN_400
            status_text.value = "SUCCESS: Authenticity & Integrity Verified! Data is untouched."
            status_box.bgcolor = ft.Colors.GREEN_900
        else:
            status_icon.name = ft.Icons.GPP_BAD
            status_icon.color = ft.Colors.RED_400
            status_text.value = "ALERT: Verification Failed! Tampering or wrong key detected."
            status_box.bgcolor = ft.Colors.RED_900

        page.update()

    def on_tamper_click(e):
        if ver_msg.value:
            ver_msg.value += " [TAMPERED]"
            status_icon.name = ft.Icons.WARNING_AMBER
            status_icon.color = ft.Colors.AMBER_400
            status_text.value = "Message modified! Click 'Verify Authenticity' to see detection."
            status_box.bgcolor = ft.Colors.AMBER_900
            page.update()

    btn_generate = ft.ElevatedButton(
        text="Generate MAC Tag",
        icon=ft.Icons.AUTO_FIX_HIGH,
        on_click=on_generate_click,
        style=ft.ButtonStyle(
            color=ft.Colors.WHITE,
            bgcolor=ft.Colors.CYAN_700,
            padding=15,
        ),
    )

    btn_verify = ft.ElevatedButton(
        text="Verify Authenticity",
        icon=ft.Icons.SHIELD,
        on_click=on_verify_click,
        style=ft.ButtonStyle(
            color=ft.Colors.WHITE,
            bgcolor=ft.Colors.GREEN_700,
            padding=15,
        ),
    )

    btn_tamper = ft.OutlinedButton(
        text="Simulate Tampering",
        icon=ft.Icons.BUG_REPORT,
        on_click=on_tamper_click,
        style=ft.ButtonStyle(color=ft.Colors.RED_400),
    )

    generator_card = ft.Card(
        content=ft.Container(
            content=ft.Column(
                controls=[
                    ft.Text("1. MAC Generator (Sender)", size=18, weight=ft.FontWeight.BOLD),
                    gen_key,
                    gen_msg,
                    ft.Row([btn_generate], alignment=ft.MainAxisAlignment.END),
                    gen_mac_out,
                ],
                spacing=15,
            ),
            padding=20,
        ),
        elevation=5,
    )

    verifier_card = ft.Card(
        content=ft.Container(
            content=ft.Column(
                controls=[
                    ft.Text("2. MAC Verifier (Receiver)", size=18, weight=ft.FontWeight.BOLD),
                    ver_key,
                    ver_msg,
                    ver_mac,
                    ft.Row(
                        [btn_tamper, btn_verify],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    ft.Divider(height=10, color=ft.Colors.TRANSPARENT),
                    status_box,
                ],
                spacing=15,
            ),
            padding=20,
        ),
        elevation=5,
    )

    page.add(
        header,
        ft.Divider(height=20, color=ft.Colors.OUTLINE),
        generator_card,
        ft.Container(height=10),
        verifier_card,
    )


if __name__ == "__main__":
    ft.app(target=main)
