import flet as ft

def toggle_theme(page:ft.Page , icon_button: ft.IconButton):
    page.theme_mode = (
        ft.ThemeMode.DARK if page.theme_mode == ft.ThemeMode.LIGHT else ft.ThemeMode.LIGHT
    )

    if page.theme_mode == ft.ThemeMode.DARK:
        icon_button.icon = ft.Icons.BRIGHTNESS_2_OUTLINED

    else:
        icon_button.icon = ft.Icons.WB_SUNNY_OUTLINED
    if page.appbar:
        page.appbar.bgcolor = "white"

    page.update()