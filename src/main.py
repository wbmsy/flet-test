import flet as ft

from calculator import CalculatorApp


def main(page: ft.Page):
    page.title = "Tutorials"
    cal = CalculatorApp()
    page.add(cal)


if __name__ == "__main__":
    ft.run(main)
