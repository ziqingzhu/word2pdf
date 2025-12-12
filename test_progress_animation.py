#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试进度条动画是否工作
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time

class TestApp:
    def __init__(self, root):
        self.root = root
        self.root.title("进度条动画测试")
        self.root.geometry("600x400")
        
        # 说明
        info = tk.Label(root, text="测试进度条动画是否在后台任务时正常工作", 
                       font=("微软雅黑", 12, "bold"))
        info.pack(pady=20)
        
        # 进度条容器
        container = tk.Frame(root, bg='#E0E0E0', relief=tk.SUNKEN, bd=2)
        container.pack(padx=50, pady=20, fill=tk.X)
        
        # 配置样式
        style = ttk.Style()
        style.theme_use('default')
        style.configure("Test.Horizontal.TProgressbar",
                       troughcolor='#E0E0E0',
                       background='#2196F3',
                       thickness=25)
        
        self.progress = ttk.Progressbar(container,
                                       style="Test.Horizontal.TProgressbar",
                                       mode='determinate',
                                       maximum=100)
        self.progress.pack(fill=tk.X, padx=2, pady=2)
        
        # 状态标签
        self.status = tk.Label(root, text="就绪", font=("微软雅黑", 11))
        self.status.pack(pady=10)
        
        # 调试信息
        self.debug = tk.Label(root, text="", font=("微软雅黑", 9), fg="blue")
        self.debug.pack(pady=5)
        
        # 按钮
        self.btn = tk.Button(root, text="开始测试（模拟3秒转换）",
                           command=self.start_test,
                           font=("微软雅黑", 12),
                           bg='#4CAF50', fg='white',
                           padx=30, pady=10)
        self.btn.pack(pady=20)
        
        # 动画变量
        self.running = False
        self.value = 0
        self.animation_count = 0
    
    def start_test(self):
        print("=== 开始测试 ===")
        self.btn.config(state='disabled')
        self.status.config(text="⏳ 正在处理...")
        
        # 重置计数器
        self.animation_count = 0
        
        # 启动进度条动画
        self.running = True
        self.value = 0
        self.progress['value'] = 0
        
        print("调用 root.update_idletasks() 和 root.update()")
        self.root.update_idletasks()
        self.root.update()
        
        print("启动动画")
        self.animate()
        
        # 启动后台任务
        print("启动后台线程")
        thread = threading.Thread(target=self.background_task)
        thread.daemon = True
        thread.start()
    
    def animate(self):
        if not self.running:
            print("动画停止（running=False）")
            return
        
        # 更新进度条
        self.value = (self.value + 3) % 101
        self.animation_count += 1
        
        try:
            self.progress['value'] = self.value
            self.debug.config(text=f"动画帧: {self.animation_count}, 值: {self.value}")
            print(f"动画更新: 帧#{self.animation_count}, 值={self.value}")
            self.root.update_idletasks()
        except Exception as e:
            print(f"动画更新异常: {e}")
        
        # 继续动画
        if self.running:
            self.root.after(20, self.animate)
    
    def background_task(self):
        print("后台任务开始")
        time.sleep(3)  # 模拟转换
        print("后台任务完成")
        
        # 在主线程中完成
        self.root.after(0, self.finish)
    
    def finish(self):
        print("=== 完成 ===")
        self.running = False
        self.progress['value'] = 100
        self.status.config(text=f"✅ 完成！动画运行了 {self.animation_count} 帧")
        messagebox.showinfo("完成", f"测试完成！\n\n进度条动画运行了 {self.animation_count} 帧")
        
        # 重置
        self.btn.config(state='normal')
        self.root.after(2000, self.reset)
    
    def reset(self):
        self.progress['value'] = 0
        self.status.config(text="就绪")
        self.debug.config(text="")
        self.animation_count = 0

def main():
    root = tk.Tk()
    app = TestApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()

