#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试Word转换时进度条是否工作
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
import os

class TestApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Word转换进度条测试")
        self.root.geometry("700x400")
        
        # 标题
        title = tk.Label(root, text="测试Word转换时进度条", 
                        font=("微软雅黑", 14, "bold"))
        title.pack(pady=20)
        
        # 进度条容器
        container = tk.Frame(root, bg='#E0E0E0', relief=tk.SUNKEN, bd=2)
        container.pack(padx=50, pady=20, fill=tk.X)
        
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Test.Horizontal.TProgressbar",
                       troughcolor='#E0E0E0',
                       background='#2196F3',
                       thickness=30)
        
        self.progress = ttk.Progressbar(container,
                                       style="Test.Horizontal.TProgressbar",
                                       mode='determinate',
                                       maximum=100)
        self.progress.pack(fill=tk.X, padx=3, pady=3, ipady=5)
        self.progress['value'] = 5
        
        # 状态
        self.status = tk.Label(root, text="就绪", font=("微软雅黑", 11))
        self.status.pack(pady=10)
        
        # 调试信息
        self.debug = tk.Label(root, text="", font=("微软雅黑", 9), fg="blue")
        self.debug.pack(pady=5)
        
        # 按钮
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=20)
        
        self.btn1 = tk.Button(btn_frame, text="测试Word转换（5秒）",
                             command=self.test_word_conversion,
                             font=("微软雅黑", 11),
                             bg='#4CAF50', fg='white',
                             padx=20, pady=10)
        self.btn1.pack(side=tk.LEFT, padx=10)
        
        self.btn2 = tk.Button(btn_frame, text="测试简单转换（3秒）",
                             command=self.test_simple,
                             font=("微软雅黑", 11),
                             bg='#2196F3', fg='white',
                             padx=20, pady=10)
        self.btn2.pack(side=tk.LEFT, padx=10)
        
        self.running = False
        self.value = 5
        self.count = 0
    
    def start_animation(self):
        """启动进度条动画"""
        print("启动动画")
        self.running = True
        self.value = 5
        self.progress['value'] = 5
        self.count = 0
        
        self.root.update_idletasks()
        self.root.update()
        
        self.animate()
    
    def animate(self):
        """进度条动画"""
        if not self.running:
            print("动画停止")
            return
        
        self.value += 3
        if self.value > 95:
            self.value = 5
        
        self.count += 1
        self.progress['value'] = self.value
        self.debug.config(text=f"动画帧: {self.count}, 值: {self.value}%")
        
        if self.count % 50 == 0:
            print(f"动画运行中... 帧#{self.count}")
        
        if self.running:
            self.root.after(20, self.animate)
    
    def test_word_conversion(self):
        """测试模拟Word转换（可能阻塞）"""
        print("\n=== 测试Word转换 ===")
        self.btn1.config(state='disabled')
        self.btn2.config(state='disabled')
        self.status.config(text="⏳ 模拟Word转换中...")
        
        # 启动动画
        self.start_animation()
        
        # 模拟Word COM调用（可能阻塞）
        def task():
            print("后台任务：开始模拟Word转换")
            time.sleep(5)
            print("后台任务：Word转换完成")
            self.root.after(0, self.finish)
        
        thread = threading.Thread(target=task)
        thread.daemon = True
        thread.start()
    
    def test_simple(self):
        """测试简单转换"""
        print("\n=== 测试简单转换 ===")
        self.btn1.config(state='disabled')
        self.btn2.config(state='disabled')
        self.status.config(text="⏳ 简单转换中...")
        
        # 启动动画
        self.start_animation()
        
        # 简单任务
        def task():
            print("后台任务：开始简单转换")
            time.sleep(3)
            print("后台任务：简单转换完成")
            self.root.after(0, self.finish)
        
        thread = threading.Thread(target=task)
        thread.daemon = True
        thread.start()
    
    def finish(self):
        """完成"""
        print("=== 完成 ===")
        self.running = False
        self.progress['value'] = 100
        self.status.config(text=f"✅ 完成！动画运行了 {self.count} 帧")
        
        messagebox.showinfo("完成", f"任务完成！\n动画运行了 {self.count} 帧")
        
        self.btn1.config(state='normal')
        self.btn2.config(state='normal')
        self.root.after(2000, self.reset)
    
    def reset(self):
        """重置"""
        self.progress['value'] = 5
        self.status.config(text="就绪")
        self.debug.config(text="")

def main():
    root = tk.Tk()
    app = TestApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()

