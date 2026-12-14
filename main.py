from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.core.window import Window

Window.clearcolor = (0.06, 0.06, 0.08, 1)


class Calculator(App):

    def build(self):
        self.expression = ""

        root = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=12
        )

        self.display = TextInput(
            text="0",
            font_size=36,
            readonly=True,
            halign="right",
            multiline=False,
            background_color=(0.12, 0.12, 0.15, 1),
            foreground_color=(1, 1, 1, 1)
        )

        root.add_widget(self.display)

        buttons = [
            ["C", "⌫", "%", "÷"],
            ["7", "8", "9", "×"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["0", ".", "=",]
        ]

        grid = GridLayout(cols=4, spacing=8)

        for row in buttons:
            for char in row:
                btn = Button(
                    text=char,
                    font_size=25,
                    background_normal="",
                    background_color=(0.18, 0.18, 0.23, 1)
                )
                btn.bind(on_press=self.press)
                grid.add_widget(btn)

        root.add_widget(grid)
        return root

    def press(self, button):
        char = button.text

        if char == "C":
            self.expression = ""

        elif char == "⌫":
            self.expression = self.expression[:-1]

        elif char == "=":
            try:
                allowed = "0123456789.+-*/%() "
                if all(c in allowed for c in self.expression):
                    self.expression = str(
                        eval(self.expression, {"builtins": None}, {})
                    )
                else:
                    self.expression = "Error"
            except Exception:
                self.expression = "Error"

        elif char == "×":
            self.expression += "*"

        elif char == "÷":
            self.expression += "/"

        else:
            if self.expression == "Error":
                self.expression = ""
            self.expression += char

        self.display.text = self.expression or "0"


if name == "main":
    Calculator().run()
