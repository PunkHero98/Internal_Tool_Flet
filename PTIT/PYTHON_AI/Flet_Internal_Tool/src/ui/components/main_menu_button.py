import flet as ft


def main_menu_button(label: str) -> ft.ElevatedButton:
    return ft.ElevatedButton(
        text=label,
        on_click=lambda e: print(f"Clicked {label}"),
        width=250,
        height=50,
        style=ft.ButtonStyle(
            bgcolor={
                ft.ControlState.DEFAULT: ft.Colors.with_opacity(0.1, ft.Colors.SURFACE),
                ft.ControlState.HOVERED: ft.Colors.with_opacity(0.2, ft.Colors.SURFACE),
                ft.ControlState.PRESSED: ft.Colors.with_opacity(0.3, ft.Colors.SURFACE),
            },
            color={
                ft.ControlState.DEFAULT: ft.Colors.PRIMARY,
                ft.ControlState.HOVERED: ft.Colors.PRIMARY,
            },
            overlay_color={
                ft.ControlState.HOVERED: ft.Colors.with_opacity(0.1, ft.Colors.PRIMARY),
                ft.ControlState.PRESSED: ft.Colors.with_opacity(0.2, ft.Colors.PRIMARY),
            },
            elevation={
                ft.ControlState.DEFAULT: 2,
                ft.ControlState.HOVERED: 6,
                ft.ControlState.PRESSED: 1,
            },
            shape=ft.RoundedRectangleBorder(radius=12),
            text_style=ft.TextStyle(
                size=16,
                weight=ft.FontWeight.W_500,
                letter_spacing=0.5,
            ),
            padding=ft.Padding(left=20, right=20, top=15, bottom=15),
            side=ft.BorderSide(
                width=1,
                color=ft.Colors.with_opacity(0.2, ft.Colors.ON_SURFACE)
            ),
        ),
    )