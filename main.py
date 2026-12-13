import tkinter as tk
from tkinter import ttk
import random

# 12星座列表
star_list = ["白羊座","金牛座","双子座","巨蟹座","狮子座","处女座",
             "天秤座","天蝎座","射手座","摩羯座","水瓶座","双鱼座"]

fortune_dict = {
    "白羊座":["今天活力满满，适合主动出击","做事不要急躁，三思而后行","贵人缘不错"],
    "金牛座":["财运平稳，适合存钱","别纠结小事，放宽心态","适合慢慢推进计划"],
    "双子座":["沟通运气很好，适合交朋友","想法很多，注意落地执行","容易分心，专注一点"],
    "巨蟹座":["情绪比较敏感，多照顾自己","家人方面运势不错","适合宅下来休息"],
    "狮子座":["自信心拉满，适合展示自己","不要太强势，顾及别人感受","机会会来找你"],
    "处女座":["适合整理、复盘、查漏补缺","别过度挑剔自己","小事不用反复纠结"],
    "天秤座":["社交很舒服，适合约会聚会","选择困难，尽快做决定","人缘加分"],
    "天蝎座":["洞察力很强，适合思考规划","情绪内敛，别闷在心里","暗藏小机遇"],
    "射手座":["适合外出、学习新东西","不要冲动消费","眼界放开一点"],
    "摩羯座":["稳步推进，厚积薄发","压力偏大，记得休息","努力会有回报"],
    "水瓶座":["脑洞很大，适合创新想法","想法独特，别人不一定理解","随缘交友"],
    "双鱼座":["想象力丰富，适合放松","容易多想，别内耗","温柔待人"]
}

color_list = ["红色", "橙色", "黄色", "绿色", "蓝色", "紫色"]

def refresh():
    # 获取选中星座
    select_star = combo.get()
    if select_star == "":
        text_fortune.set("请先选择星座！")
        return
    # 随机挑一句这个星座的运势
    one_fortune = random.choice(fortune_dict[select_star])
    text_fortune.set(one_fortune)
    text_color.set(random.choice(color_list))
    text_num.set(str(random.randint(1,99)))

root = tk.Tk()
root.title("✨星座运势")
root.geometry("450x380")
root.resizable(False, False)

# 标题
ttk.Label(root, text="✨星座运势", font=("",20)).pack(pady=10)

# 星座下拉框
ttk.Label(root, text="选择你的星座：").pack()
combo = ttk.Combobox(root, values=star_list, state="readonly", font=("",12))
combo.pack(pady=5)

# 运势展示
ttk.Label(root, text="今日运势：", font=("",12)).pack(pady=3)
text_fortune = tk.StringVar()
ttk.Label(root, textvariable=text_fortune, wraplength=380, font=("",12)).pack()

ttk.Label(root, text="幸运色：", font=("",12)).pack(pady=3)
text_color = tk.StringVar()
ttk.Label(root, textvariable=text_color).pack()

ttk.Label(root, text="幸运数字：", font=("",12)).pack(pady=3)
text_num = tk.StringVar()
ttk.Label(root, textvariable=text_num).pack()

# 刷新按钮
ttk.Button(root, text="换一卦", command=refresh).pack(pady=10)

root.mainloop()
