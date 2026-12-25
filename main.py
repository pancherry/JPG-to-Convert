import flet as ft


def main(page: ft.Page):
    page.title = "My Universal App"
    page.theme_mode = ft.ThemeMode.DARK
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.padding = 24

    counter = ft.Text("နှိပ်သည့်အကြိမ်: 0", size=18, color=ft.colors.BLUE_200)
    count = {"value": 0}

    def on_click(e):
        count["value"] += 1
        counter.value = f"နှိပ်သည့်အကြိမ်: {count['value']}"
        page.update()

    page.add(
        ft.Icon(ft.icons.PHONE_ANDROID, size=64, color=ft.colors.CYAN_300),
        ft.Text("မင်္ဂလာပါ!", size=28, weight=ft.FontWeight.BOLD),
        ft.Text(
            "ဒါက Python (Flet) Universal Mobile App Template ဖြစ်ပါတယ်။",
            text_align=ft.TextAlign.CENTER,
            size=15,
        ),
        ft.ElevatedButton("နှိပ်ကြည့်ပါ", on_click=on_click, width=220),
        counter,
    )


ft.app(target=main)
