import flet as ft

from calculator import CalculatorApp
from todo import TodoApp


def main(page: ft.Page):
    page.title = "Tutorials"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    cal = CalculatorApp()
    todo = TodoApp()
    view = ft.Row(
        alignment=ft.MainAxisAlignment.CENTER,
        vertical_alignment=ft.CrossAxisAlignment.START,
        spacing=20,
        controls=[
            ft.Column(
                controls=[
                    ft.Text(value="Calc App", style=ft.TextStyle(size=30, color=ft.Colors.BLUE)),
                    cal
                ]
            ),
            ft.Column(
                controls=[
                    ft.Text(value="Todo App", style=ft.TextStyle(size=30), color=ft.Colors.BLUE),
                    todo
                ]
            )
        ]
    )
    page.add(view)


if __name__ == "__main__":
    ft.run(main)
