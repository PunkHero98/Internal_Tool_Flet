import flet as ft

def main_menu_view(on_tab_change) -> ft.NavigationRail:
    destinations = [
        ft.NavigationRailDestination(
            icon=ft.Icons.OUTBOND_OUTLINED,
            selected_icon=ft.Icons.OUTBOUND,
            label_content=ft.Text("Combine Excel Sheets"),
        ),
        ft.NavigationRailDestination(
            icon=ft.Icons.STAR_OUTLINED,
            selected_icon=ft.Icons.STAR,
            label_content=ft.Text("Diagnose Diagram"),
        ),
        ft.NavigationRailDestination(
            icon=ft.Icons.PICTURE_AS_PDF_OUTLINED,
            selected_icon=ft.Icons.PICTURE_AS_PDF,
            label_content=ft.Text("Export to PDF"),
        ),
        ft.NavigationRailDestination(
            icon=ft.Icons.PLAY_FOR_WORK_OUTLINED,
            selected_icon=ft.Icons.PLAY_FOR_WORK,
            label_content=ft.Text("Import from PDF"),
        ),
        ft.NavigationRailDestination(
            icon=ft.Icons.FILE_OPEN_OUTLINED,
            selected_icon=ft.Icons.FILE_OPEN,
            label_content=ft.Text("Import from Excel"),
        ),
        ft.NavigationRailDestination(
            icon=ft.Icons.SETTINGS_OUTLINED,
            selected_icon=ft.Icons.SETTINGS,
            label_content=ft.Text("Settings"),
        ),
    ]

    def rail_change(e):
        index = e.control.selected_index
        label = destinations[index].label_content.value
        on_tab_change(index, label)  # gửi index + label về main

    return ft.NavigationRail(
        label_type=ft.NavigationRailLabelType.ALL,
        min_width=100,
        min_extended_width=400,
        group_alignment=-0.9,
        destinations=destinations,
        on_change=rail_change,
    )
