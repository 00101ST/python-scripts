import tkinter as tk
import random
from tkinter import DISABLED, messagebox
import sys


class MainCommand:
    """管理翻牌游戏的状态和配对逻辑。"""

    def __init__(self):
        # 卡片上的符号：每个符号出现两次，以组成一对。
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

        # 按钮对象和每个位置对应的符号。
        self.buttons = {}
        self.button_symbols = {}

        # 标记当前是否正在翻第一张卡。
        self.frist = True

        # 保存第一张卡的位置。
        self.previousX = 0
        self.previousY = 0

        self.move = 0  # 玩家点击卡片的总次数
        self.pairs = 0  # 已成功配对的卡片对数

    def disrupt_list(self):
        """打乱符号列表，生成随机卡片位置。"""
        random.shuffle(self.unicode_list)

    def show_symbol(self, x, y):
        """翻开指定位置的卡片，并检查是否与上一张卡匹配。"""
        self.move += 1

        # 已配对的卡片不能再次翻动，空白卡片不允许重复处理。
        if self.buttons[x, y]['state'] == DISABLED or self.buttons[x, y]['text'] != '':
            return

        # 显示当前卡片的符号。
        self.buttons[x, y]['text'] = self.button_symbols[x, y]

        if self.frist:
            # 第一张卡只记录位置，等待玩家翻第二张。
            self.previousX = x
            self.previousY = y
            self.frist = False
        else:
            px, py = self.previousX, self.previousY

            # 点击同一张卡片时不进行配对判断。
            if px == x and py == y:
                return

            if self.button_symbols[px, py] == self.button_symbols[x, y]:
                # 两张卡符号相同，将它们设为不可用并计入配对数。
                self.buttons[px, py]['state'] = DISABLED
                self.buttons[x, y]['state'] = DISABLED
                self.pairs += 1

                # 所有卡片配对完成后，显示成绩并退出游戏。
                if self.pairs == len(self.buttons)/2:
                    messagebox.showinfo("成绩", f"你一共点击了{self.move}次")
                    messagebox.showinfo("游戏提示", "感谢您的使用！")
                    sys.exit()
                self.frist = True
            else:
                def hide_cards():
                    # 配对失败时延迟翻回两张卡。
                    self.buttons[px, py]['text'] = ''
                    self.buttons[x, y]['text'] = ''
                    self.frist = True

                self.previousX = -1
                self.previousY = -1

                # 给玩家留出 500 毫秒观察两张不匹配的卡片。
                self.buttons[px, py].after(500, hide_cards)


class Window:
    """创建并管理 Tkinter 游戏窗口。"""

    def __init__(self, title):
        self.root = tk.Tk()
        self.root.title(str(title))
        self.root.resizable(width=False, height=False)

    def window_layout(self):
        """初始化按钮布局并随机分配卡片符号。"""
        main = MainCommand()
        main.disrupt_list()

        # 创建 6 列 4 行，共 24 张卡片。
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
        """进入 Tkinter 主事件循环。"""
        self.root.mainloop()


if __name__ == '__main__':
    show_window = Window('')
    show_window.window_layout()
    show_window.run()
