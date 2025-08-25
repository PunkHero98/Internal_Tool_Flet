import flet as ft
import pandas as pd

def combine_excel_view(page: ft.Page) -> ft.Container:
    selected_path = ft.Text("No file selected")

    # Dropdowns (ban đầu disabled)
    dropdown1 = ft.Dropdown(
        border=ft.InputBorder.UNDERLINE,
        options=[],
        disabled=True,
        width=200,
    )
    dropdown2 = ft.Dropdown(
        border=ft.InputBorder.UNDERLINE,
        options=[],
        disabled=True,
        width=200,
    )

    def update_dropdowns(sheet_names):
        """Cập nhật options cho cả 2 dropdown."""
        dropdown1.options = [ft.dropdown.Option(name) for name in sheet_names]
        dropdown2.options = [ft.dropdown.Option(name) for name in sheet_names]
        dropdown1.disabled = False
        dropdown2.disabled = False
        dropdown1.value = None
        dropdown2.value = None
        dropdown1.update()
        dropdown2.update()

    def sync_dropdowns(e):
        """Nếu chọn tab1 thì tab2 disable tab đó, và ngược lại."""
        if e.control == dropdown1:
            chosen = dropdown1.value
            dropdown2.options = [
                ft.dropdown.Option(name, disabled=(name == chosen))
                for name in [opt.key for opt in dropdown1.options]
            ]
            dropdown2.update()
        elif e.control == dropdown2:
            chosen = dropdown2.value
            dropdown1.options = [
                ft.dropdown.Option(name, disabled=(name == chosen))
                for name in [opt.key for opt in dropdown2.options]
            ]
            dropdown1.update()

    dropdown1.on_change = sync_dropdowns
    dropdown2.on_change = sync_dropdowns

    def on_dialog_result(e: ft.FilePickerResultEvent):
        if e.files:
            file_path = e.files[0].path
            selected_path.value = file_path

            try:
                # Lấy sheet names bằng pandas
                sheet_names = pd.ExcelFile(file_path).sheet_names
                update_dropdowns(sheet_names)
            except Exception as ex:
                selected_path.value = f"Error reading Excel: {ex}"

            selected_path.update()

    file_picker = ft.FilePicker(on_result=on_dialog_result)
    page.overlay.append(file_picker)
    page.update()

    return ft.Container(
        ft.Column(
            [
                ft.ElevatedButton(
                    text="Choose Excel File",
                    on_click=lambda _: file_picker.pick_files(
                        allowed_extensions=["xlsx", "xls"],
                        allow_multiple=False
                    )
                ),
                selected_path,
                ft.Row(
                    [
                        ft.Row(
                            [
                                ft.Text("Select Tab 1: ", weight=ft.FontWeight.BOLD),
                                dropdown1,
                            ]
                        ),
                        ft.Row(
                            [
                                ft.Text("Select Tab 2: ", weight=ft.FontWeight.BOLD),
                                dropdown2,
                            ]
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.ElevatedButton(
                    text="Combine Sheets",
                    on_click=lambda e: print(f"Combining {dropdown1.value} and {dropdown2.value} from {selected_path.value}"),
                    disabled=True  # Ban đầu disabled, có thể enable khi cả 2 dropdown có giá trị
                )
            ],
            alignment=ft.MainAxisAlignment.START,
        )
    )
