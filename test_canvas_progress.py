#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试Canvas进度条
"""

import tkinter as tk
import threading
import time

def test():
    root = tk.Tk()
    root.title("Canvas进度条测试")
    root.geometry("600x300")
    
    # 创建Canvas进度条
    container = tk.Frame(root, bg='#E0E0E0', relief=tk.SUNKEN, bd=2)
    container.pack(padx=50, pady=50, fill=tk.X)
    
    canvas = tk.Canvas(container, height=30, bg='#F0F0F0', highlightthickness=0)
    canvas.pack(fill=tk.X, padx=2, pady=2)
    
    # 创建进度条矩形
    bar = canvas.create_rectangle(0, 0, 0, 30, fill='#2196F3', outline='')
    
    status = tk.Label(root, text="就绪", font=("微软雅黑", 12))
    status.pack(pady=10)
    
    # 进度条变量
    running = False
    position = 0
    
    def animate():
        nonlocal position, running
        if not running:
            return
        
        # 获取Canvas宽度
        width = canvas.winfo_width()
        print(f"Canvas宽度: {width}")
        
        if width <= 1:
            print("Canvas还未渲染，等待...")
            root.after(50, animate)
            return
        
        # 计算进度条
        bar_width = int(width * 0.2)
        position = (position + 5) % (width + bar_width)
        
        x1 = position - bar_width
        x2 = position
        
        # 更新位置
        canvas.coords(bar, x1, 0, x2, 30)
        print(f"更新进度条位置: x1={x1}, x2={x2}")
        
        if running:
            root.after(20, animate)
    
    def start():
        nonlocal running, position
        status.config(text="⏳ 进度条启动中...")
        print("启动进度条...")
        
        running = True
        position = 0
        
        # 强制更新界面
        root.update_idletasks()
        root.update()
        
        print(f"Canvas初始宽度: {canvas.winfo_width()}")
        
        animate()
        
        # 模拟后台任务
        def task():
            time.sleep(3)
            root.after(0, stop)
        
        threading.Thread(target=task, daemon=True).start()
    
    def stop():
        nonlocal running
        running = False
        # 填满进度条
        width = canvas.winfo_width()
        canvas.coords(bar, 0, 0, width, 30)
        status.config(text="✅ 完成！")
        
        # 2秒后重置
        root.after(2000, reset)
    
    def reset():
        canvas.coords(bar, 0, 0, 0, 30)
        status.config(text="就绪")
    
    btn = tk.Button(
        root,
        text="开始测试",
        command=start,
        font=("微软雅黑", 12),
        bg='#4CAF50',
        fg='white',
        padx=30,
        pady=10
    )
    btn.pack(pady=20)
    
    root.mainloop()

if __name__ == "__main__":
    test()

