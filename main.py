import tkinter as tk
from tkinter import ttk
import random

# 运势库
fortune_list = [
    "今日运势：大吉",
    "今日运势：中吉",
    "今日运势：小吉",
    "今日运势：平平",
    "今日运势：稍差"
]
color_list = ["红色", "橙色", "黄色", "绿色", "蓝色", "紫色"]

def refresh():
    # 刷新运势
    text_fortune.set(random.choice(fortune_list))
    text_color.set(random.choice(color_list))
    text_num.set(str(random.randint(1,99)))

# 创建窗口
root = tk.Tk()
root.title("运势面板 fortune-panel")
root.geometry("420x320")
root.resizable(False, False)

text_fortune = tk.StringVar()
text_color = tk.StringVar()
text_num = tk.StringVar()

# 标题
ttk.Label(root, text="✨ 每日运势", font=("",18)).pack(pady=10)

# 运势
ttk.Label(root, textvariable=text_fortune, font=("",14)).pack(pady=5)
# 幸运色
ttk.Label(root, text="幸运色：", font=("",12)).pack()
ttk.Label(root, textvariable=text_color, font=("",12)).pack(pady=2)
# 幸运数字
ttk.Label(root, text="幸运数字：", font=("",12)).pack()
ttk.Label(root, textvariable=text_num, font=("",12)).pack(pady=2)

# 刷新按钮
ttk.Button(root, text="换一卦", command=refresh).pack(pady=10)

# 初始加载
refresh()

root.mainloop()
