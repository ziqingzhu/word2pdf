#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
最简单的进度条测试 - 诊断问题
"""

import tkinter as tk
from tkinter import ttk
import threading
import time

def main():
    root = tk.Tk()
    root.title("进度条诊断测试")
    root.geometry("600x400")
    
    # 标题
    title = tk.Label(root, text="进度条诊断测试", font=("微软雅黑", 16, "bold"))
    title.pack(pady=20)
    
    # 方法1: 默认样式进度条
    label1 = tk.Label(root, text="方法1: 默认样式 (indeterminate)", font=("微软雅黑", 10))
    label1.pack(pady=(20, 5))
    
    progress1 = ttk.Progressbar(root, mode='indeterminate', length=500)
    progress1.pack(pady=5)
    
    # 方法2: 自定义样式进度条
    label2 = tk.Label(root, text="方法2: 自定义样式 (indeterminate)", font=("微软雅黑", 10))
    label2.pack(pady=(20, 5))
    
    style = ttk.Style()
    style.theme_use('default')
    style.configure(
        "Custom.Horizontal.TProgressbar",
        troughcolor='#E0E0E0',
        background='#2196F3',
        thickness=25
    )
    
    progress2 = ttk.Progressbar(root, mode='indeterminate', style="Custom.Horizontal.TProgressbar", length=500)
    progress2.pack(pady=5)
    
    # 方法3: determinate模式
    label3 = tk.Label(root, text="方法3: determinate模式 (模拟进度)", font=("微软雅黑", 10))
    label3.pack(pady=(20, 5))
    
    progress3 = ttk.Progressbar(root, mode='determinate', length=500, maximum=100)
    progress3.pack(pady=5)
    
    # 状态标签
    status = tk.Label(root, text="准备就绪", font=("微软雅黑", 10), fg="blue")
    status.pack(pady=20)
    
    def test_method1():
        status.config(text="测试方法1: 启动进度条...")
        progress1['value'] = 0
        root.update_idletasks()
        progress1.start(10)
        root.update()
        
        def finish():
            time.sleep(3)
            root.after(0, lambda: progress1.stop())
            root.after(0, lambda: status.config(text="方法1完成！"))
        
        threading.Thread(target=finish, daemon=True).start()
    
    def test_method2():
        status.config(text="测试方法2: 启动进度条...")
        progress2['value'] = 0
        root.update_idletasks()
        progress2.start(10)
        root.update()
        
        def finish():
            time.sleep(3)
            root.after(0, lambda: progress2.stop())
            root.after(0, lambda: status.config(text="方法2完成！"))
        
        threading.Thread(target=finish, daemon=True).start()
    
    def test_method3():
        status.config(text="测试方法3: 模拟进度...")
        progress3['value'] = 0
        
        def animate():
            for i in range(101):
                root.after(i * 30, lambda v=i: progress3.config(value=v))
            root.after(3100, lambda: status.config(text="方法3完成！"))
        
        threading.Thread(target=animate, daemon=True).start()
    
    # 按钮
    btn_frame = tk.Frame(root)
    btn_frame.pack(pady=10)
    
    btn1 = tk.Button(btn_frame, text="测试方法1", command=test_method1, padx=20, pady=10, bg="#4CAF50", fg="white")
    btn1.pack(side=tk.LEFT, padx=5)
    
    btn2 = tk.Button(btn_frame, text="测试方法2", command=test_method2, padx=20, pady=10, bg="#2196F3", fg="white")
    btn2.pack(side=tk.LEFT, padx=5)
    
    btn3 = tk.Button(btn_frame, text="测试方法3", command=test_method3, padx=20, pady=10, bg="#FF9800", fg="white")
    btn3.pack(side=tk.LEFT, padx=5)
    
    root.mainloop()

if __name__ == "__main__":
    main()

