#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试GUI布局 - 确认进度条是否显示
"""

import tkinter as tk
from tkinter import ttk

def test():
    root = tk.Tk()
    root.title("布局测试")
    root.geometry("700x650")
    root.configure(bg='#F5F7FA')
    
    # 标题栏
    header = tk.Frame(root, bg='#2196F3', height=80)
    header.pack(fill=tk.X)
    header.pack_propagate(False)
    
    title = tk.Label(header, text="📄 Word & PDF 转换工具", 
                     font=("微软雅黑", 20, "bold"), 
                     bg='#2196F3', fg='white')
    title.pack(expand=True)
    
    # 主内容区
    main = tk.Frame(root, bg='#F5F7FA')
    main.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)
    
    # 转换类型卡片
    type_card = tk.Frame(main, bg='white', relief=tk.FLAT, bd=0)
    type_card.pack(fill=tk.X, pady=(0, 20))
    
    type_label = tk.Label(type_card, text="选择转换类型", 
                          font=("微软雅黑", 11, "bold"), 
                          bg='white')
    type_label.pack(padx=20, pady=15)
    
    # 文件选择卡片
    file_card = tk.Frame(main, bg='white', relief=tk.FLAT)
    file_card.pack(fill=tk.X, pady=(0, 20))
    
    file_label = tk.Label(file_card, text="📂 选择文件", 
                          font=("微软雅黑", 10, "bold"), 
                          bg='white')
    file_label.pack(padx=20, pady=15)
    
    # 转换按钮
    convert_btn = tk.Button(main, text="✨ 开始转换", 
                           font=("微软雅黑", 14, "bold"),
                           bg='#4CAF50', fg="white", 
                           relief=tk.FLAT, padx=40, pady=15)
    convert_btn.pack(pady=(10, 20))
    
    # ========== 进度条卡片 ==========
    progress_card = tk.Frame(main, bg='white', relief=tk.RIDGE, bd=1)
    progress_card.pack(fill=tk.X)
    
    progress_inner = tk.Frame(progress_card, bg='white')
    progress_inner.pack(padx=20, pady=15, fill=tk.X)
    
    # 进度条标题
    progress_title = tk.Label(progress_inner, text="转换进度",
                             font=("微软雅黑", 10, "bold"),
                             bg='white', fg='#333333')
    progress_title.pack(anchor=tk.W, pady=(0, 8))
    
    # 进度条容器
    progress_container = tk.Frame(progress_inner, bg='#E0E0E0', 
                                  relief=tk.SUNKEN, bd=2)
    progress_container.pack(fill=tk.X, pady=(0, 10))
    
    # 进度条
    style = ttk.Style()
    style.theme_use('default')
    style.configure("Test.Horizontal.TProgressbar",
                   troughcolor='#E0E0E0',
                   background='#2196F3',
                   thickness=25)
    
    progress = ttk.Progressbar(progress_container,
                              style="Test.Horizontal.TProgressbar",
                              mode='determinate',
                              maximum=100,
                              length=600)
    progress.pack(fill=tk.X, padx=2, pady=2)
    progress['value'] = 50  # 设置为50%以便看到
    
    # 状态标签
    status = tk.Label(progress_inner, 
                     text="✅ 就绪，请选择文件开始转换",
                     font=("微软雅黑", 9),
                     bg='white', fg='#666666')
    status.pack()
    
    # 窗口信息
    info_label = tk.Label(root, 
                         text=f"窗口尺寸: 700x650 | 可以看到进度条吗？",
                         font=("微软雅黑", 9),
                         bg='#F5F7FA', fg='red')
    info_label.pack(pady=5)
    
    root.mainloop()

if __name__ == "__main__":
    test()

