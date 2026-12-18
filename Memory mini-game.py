import tkinter as tk
import random
from tkinter import DISABLED, messagebox
import sys

class MainCommand:
    def __init__(self):
        self.unicode_list = [
            '\u25E2', '\u25E2',
            '\u2318', '\u2318',
            '\u25C6', '\u25C6',
            '\u25C7', '\u25C7',
            '\u25B0', '\u25B0',
            '\u2B53', '\u2B53',
            '\u21F1', '\u21F1',
            '\u21AF', '\u21AF',
            '\u2727', '\u2727',
            '\u27C1', '\u27C1',
            '\u2756', '\u2756',
            '\u2E38', '\u2E38'
        ]

        self.buttons = {}
        self.button_symbols = {}

        self.frist = True

        self.previousX = 0
        self.previousY = 0

        self.move = 0
        self.pairs = 0

    def disrupt_list(self):
        random.shuffle(self.unicode_list)

    def show_symbol(self, x, y):
        self.move += 1
        if self.buttons[x, y]['state'] == DISABLED or self.buttons[x, y]['text'] != '':
            return

        self.buttons[x, y]['text'] = self.button_symbols[x, y]

        if self.frist:
            self.previousX = x
            self.previousY = y
            self.frist = False
        else:
            px, py = self.previousX, self.previousY

            if px == x and py == y:
                return

            if self.button_symbols[px, py] == self.button_symbols[x, y]:
                self.buttons[px, py]['state'] = DISABLED
                self.buttons[x, y]['state'] = DISABLED
                self.pairs += 1
                if self.pairs == len(self.buttons)/2:
                    messagebox.showinfo("成绩", f"你一共点击了{self.move}次")
                    messagebox.showinfo("游戏提示", "感谢您的使用！")
                    sys.exit()
                self.frist = True
            else:
                def hide_cards():
                    self.buttons[px, py]['text'] = ''
                    self.buttons[x, y]['text'] = ''
                    self.frist = True

                self.previousX = -1
                self.previousY = -1

                self.buttons[px, py].after(500, hide_cards)

class Window:
    def __init__(self, title):
        self.root = tk.Tk()
        self.root.title(str(title))
        self.root.resizable(width=False, height=False)

    def window_layout(self):
        main = MainCommand()
        main.disrupt_list()
        for w in range(6):
            for h in range(4):
                self.button = tk.Button(command=lambda x=w, y=h: main.show_symbol(x, y),
                                        width=3,
                                        height=3
                                        )
                self.button.grid(column=w, row=h)
                main.buttons[w, h] = self.button
                main.button_symbols[w, h] = main.unicode_list.pop()

    def run(self):
        self.root.mainloop()

if __name__ == '__main__':
    show_window = Window('')
    show_window.window_layout()
    show_window.run()