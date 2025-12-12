#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Word PDF 转换工具 v3.0
支持 Word 转 PDF 和 PDF 转 Word
现代化界面 + 优化转换质量
"""

import os
import sys
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path
import threading


class ConverterGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("📄 Word PDF 转换工具")
        self.root.geometry("700x650")  # 增加窗口高度以显示进度条
        self.root.resizable(False, False)
        
        # 设置配色方案
        self.colors = {
            'primary': '#2196F3',      # 主色调（蓝色）
            'success': '#4CAF50',      # 成功色（绿色）
            'warning': '#FF9800',      # 警告色（橙色）
            'danger': '#F44336',       # 危险色（红色）
            'bg': '#F5F7FA',           # 背景色
            'card': '#FFFFFF',         # 卡片背景
            'text': '#333333',         # 文字颜色
            'text_light': '#666666',   # 浅色文字
            'border': '#E0E0E0'        # 边框颜色
        }
        
        # 设置窗口背景色
        self.root.configure(bg=self.colors['bg'])
        
        # 设置窗口居中
        self.center_window()
        
        # 创建界面
        self.create_widgets()
        
    def center_window(self):
        """窗口居中显示"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        
    def create_widgets(self):
        """创建界面组件"""
        # 顶部标题区
        header_frame = tk.Frame(self.root, bg=self.colors['primary'], height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame,
            text="📄 Word & PDF 转换工具",
            font=("微软雅黑", 20, "bold"),
            bg=self.colors['primary'],
            fg='white'
        )
        title_label.pack(expand=True)
        
        subtitle_label = tk.Label(
            header_frame,
            text="专业、快速、易用",
            font=("微软雅黑", 10),
            bg=self.colors['primary'],
            fg='white'
        )
        subtitle_label.pack()
        
        # 主内容区
        main_frame = tk.Frame(self.root, bg=self.colors['bg'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)
        
        # 转换类型选择卡片
        type_card = tk.Frame(main_frame, bg=self.colors['card'], relief=tk.FLAT, bd=0)
        type_card.pack(fill=tk.X, pady=(0, 20))
        
        # 添加阴影效果（模拟）
        type_card_inner = tk.Frame(type_card, bg=self.colors['card'])
        type_card_inner.pack(padx=2, pady=2)
        
        type_title = tk.Label(
            type_card_inner,
            text="选择转换类型",
            font=("微软雅黑", 11, "bold"),
            bg=self.colors['card'],
            fg=self.colors['text']
        )
        type_title.pack(anchor=tk.W, padx=20, pady=(15, 10))
        
        self.convert_type = tk.StringVar(value="word_to_pdf")
        
        type_buttons_frame = tk.Frame(type_card_inner, bg=self.colors['card'])
        type_buttons_frame.pack(padx=20, pady=(0, 15))
        
        # 自定义样式的单选按钮
        radio1 = tk.Radiobutton(
            type_buttons_frame,
            text="📝 Word → PDF",
            variable=self.convert_type,
            value="word_to_pdf",
            font=("微软雅黑", 11),
            bg=self.colors['card'],
            activebackground=self.colors['card'],
            selectcolor=self.colors['primary'],
            cursor="hand2"
        )
        radio1.pack(side=tk.LEFT, padx=(0, 30))
        
        radio2 = tk.Radiobutton(
            type_buttons_frame,
            text="📊 PDF → Word",
            variable=self.convert_type,
            value="pdf_to_word",
            font=("微软雅黑", 11),
            bg=self.colors['card'],
            activebackground=self.colors['card'],
            selectcolor=self.colors['primary'],
            cursor="hand2"
        )
        radio2.pack(side=tk.LEFT)
        
        # 文件选择卡片
        file_card = tk.Frame(main_frame, bg=self.colors['card'], relief=tk.FLAT)
        file_card.pack(fill=tk.X, pady=(0, 20))
        
        file_card_inner = tk.Frame(file_card, bg=self.colors['card'])
        file_card_inner.pack(padx=2, pady=2, fill=tk.X)
        
        # 选择文件
        file_label = tk.Label(
            file_card_inner,
            text="📂 选择文件",
            font=("微软雅黑", 10, "bold"),
            bg=self.colors['card'],
            fg=self.colors['text']
        )
        file_label.pack(anchor=tk.W, padx=20, pady=(15, 8))
        
        file_input_frame = tk.Frame(file_card_inner, bg=self.colors['card'])
        file_input_frame.pack(fill=tk.X, padx=20, pady=(0, 15))
        
        self.file_path = tk.StringVar()
        file_entry = tk.Entry(
            file_input_frame,
            textvariable=self.file_path,
            font=("微软雅黑", 10),
            relief=tk.SOLID,
            bd=1,
            highlightthickness=0
        )
        file_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=8)
        
        browse_btn = tk.Button(
            file_input_frame,
            text="📁 浏览",
            command=self.browse_file,
            font=("微软雅黑", 10),
            bg=self.colors['primary'],
            fg='white',
            relief=tk.FLAT,
            cursor="hand2",
            padx=20,
            pady=8
        )
        browse_btn.pack(side=tk.LEFT, padx=(10, 0))
        
        # 保存目录
        output_label = tk.Label(
            file_card_inner,
            text="💾 保存目录",
            font=("微软雅黑", 10, "bold"),
            bg=self.colors['card'],
            fg=self.colors['text']
        )
        output_label.pack(anchor=tk.W, padx=20, pady=(5, 8))
        
        output_input_frame = tk.Frame(file_card_inner, bg=self.colors['card'])
        output_input_frame.pack(fill=tk.X, padx=20, pady=(0, 15))
        
        self.output_dir = tk.StringVar()
        output_entry = tk.Entry(
            output_input_frame,
            textvariable=self.output_dir,
            font=("微软雅黑", 10),
            relief=tk.SOLID,
            bd=1,
            highlightthickness=0
        )
        output_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=8)
        
        output_btn = tk.Button(
            output_input_frame,
            text="📁 浏览",
            command=self.browse_output,
            font=("微软雅黑", 10),
            bg=self.colors['primary'],
            fg='white',
            relief=tk.FLAT,
            cursor="hand2",
            padx=20,
            pady=8
        )
        output_btn.pack(side=tk.LEFT, padx=(10, 0))
        
        # 转换按钮
        convert_btn = tk.Button(
            main_frame,
            text="✨ 开始转换",
            command=self.start_conversion,
            font=("微软雅黑", 14, "bold"),
            bg=self.colors['success'],
            fg="white",
            relief=tk.FLAT,
            cursor="hand2",
            padx=40,
            pady=15
        )
        convert_btn.pack(pady=(10, 20))
        
        # 进度条卡片
        progress_card = tk.Frame(main_frame, bg=self.colors['card'], relief=tk.RIDGE, bd=1)
        progress_card.pack(fill=tk.X)
        
        progress_inner = tk.Frame(progress_card, bg=self.colors['card'])
        progress_inner.pack(padx=20, pady=15, fill=tk.X)
        
        # 进度条标题
        progress_title = tk.Label(
            progress_inner,
            text="转换进度",
            font=("微软雅黑", 10, "bold"),
            bg=self.colors['card'],
            fg=self.colors['text']
        )
        progress_title.pack(anchor=tk.W, pady=(0, 8))
        
        # 使用ttk.Progressbar的determinate模式 + 手动动画
        progress_container = tk.Frame(progress_inner, bg='#E0E0E0', relief=tk.SUNKEN, bd=2)
        progress_container.pack(fill=tk.X, pady=(0, 10))
        
        # 配置样式 - 使用更明显的配置
        style = ttk.Style()
        style.theme_use('clam')  # clam主题的进度条更明显
        style.configure(
            "Blue.Horizontal.TProgressbar",
            troughcolor='#E0E0E0',
            background='#2196F3',
            bordercolor='#2196F3',
            lightcolor='#64B5F6',
            darkcolor='#1976D2',
            thickness=30  # 增加厚度
        )
        
        self.progress = ttk.Progressbar(
            progress_container,
            style="Blue.Horizontal.TProgressbar",
            mode='determinate',
            maximum=100,
            length=600
        )
        self.progress.pack(fill=tk.X, padx=3, pady=3, ipady=5)  # 增加内边距使其更高
        
        # 设置初始值为5%，这样即使不动画也能看到进度条
        self.progress['value'] = 5
        
        # 进度条动画变量
        self.progress_running = False
        self.progress_value = 0
        
        # 状态标签
        self.status_label = tk.Label(
            progress_inner,
            text="✅ 就绪，请选择文件开始转换",
            font=("微软雅黑", 9),
            bg=self.colors['card'],
            fg=self.colors['text_light']
        )
        self.status_label.pack()
        
    def browse_file(self):
        """浏览选择文件"""
        convert_type = self.convert_type.get()
        
        if convert_type == "word_to_pdf":
            filetypes = (("Word 文件", "*.docx *.doc"), ("所有文件", "*.*"))
            title = "选择 Word 文件"
        else:
            filetypes = (("PDF 文件", "*.pdf"), ("所有文件", "*.*"))
            title = "选择 PDF 文件"
            
        filename = filedialog.askopenfilename(title=title, filetypes=filetypes)
        
        if filename:
            self.file_path.set(filename)
            # 自动设置输出目录为文件所在目录
            if not self.output_dir.get():
                self.output_dir.set(os.path.dirname(filename))
    
    def browse_output(self):
        """浏览选择输出目录"""
        directory = filedialog.askdirectory(title="选择保存目录")
        if directory:
            self.output_dir.set(directory)
    
    def start_conversion(self):
        """开始转换"""
        file_path = self.file_path.get()
        output_dir = self.output_dir.get()
        
        if not file_path:
            messagebox.showwarning("警告", "请选择要转换的文件！")
            return
            
        if not output_dir:
            messagebox.showwarning("警告", "请选择保存目录！")
            return
            
        if not os.path.exists(file_path):
            messagebox.showerror("错误", "选择的文件不存在！")
            return
            
        if not os.path.exists(output_dir):
            messagebox.showerror("错误", "保存目录不存在！")
            return
        
        # 立即启动进度条（在主线程中）
        self._start_progress()
        
        # 在新线程中执行转换
        thread = threading.Thread(target=self.do_conversion, args=(file_path, output_dir))
        thread.daemon = True
        thread.start()
    
    def do_conversion(self, file_path, output_dir):
        """执行转换操作"""
        try:
            convert_type = self.convert_type.get()
            
            if convert_type == "word_to_pdf":
                output_file = self.word_to_pdf(file_path, output_dir)
            else:
                output_file = self.pdf_to_word(file_path, output_dir)
            
            # 在主线程中停止进度条并显示成功
            self.root.after(0, lambda: self._conversion_success(output_file))
            
        except Exception as e:
            # 在主线程中停止进度条并显示错误
            self.root.after(0, lambda: self._conversion_error(str(e)))
    
    def _start_progress(self):
        """启动进度条（主线程）"""
        # 更新状态文本
        self.update_status("⏳ 正在转换，请稍候...", self.colors['primary'])
        
        # 重置并启动进度条动画
        self.progress_running = True
        self.progress_value = 5  # 从5%开始，让进度条立刻可见
        self.progress['value'] = 5
        
        # 立即刷新界面
        self.root.update_idletasks()
        self.root.update()
        
        # 启动动画
        self._animate_progress()
    
    def _animate_progress(self):
        """进度条动画 - 来回移动效果"""
        if not self.progress_running:
            return
        
        # 更新进度条值（5-95之间循环，避免0和100）
        self.progress_value += 3
        if self.progress_value > 95:
            self.progress_value = 5
        
        self.progress['value'] = self.progress_value
        
        # 继续动画 - 不要在这里调用update，让tkinter的事件循环处理
        if self.progress_running:
            self.root.after(20, self._animate_progress)
    
    def _conversion_success(self, output_file):
        """转换成功（主线程）"""
        # 停止进度条动画
        self.progress_running = False
        
        # 填满进度条表示完成
        self.progress['value'] = 100
        
        self.update_status(f"✅ 转换成功！", self.colors['success'])
        messagebox.showinfo("✅ 成功", f"转换完成！\n\n文件已保存至:\n{output_file}")
        
        # 重置进度条到初始状态（5%）
        self.progress['value'] = 5
        self.update_status("✅ 就绪，请选择文件开始转换", self.colors['text_light'])
    
    def _conversion_error(self, error_msg):
        """转换失败（主线程）"""
        # 停止进度条动画
        self.progress_running = False
        
        # 重置进度条到初始状态（5%）
        self.progress['value'] = 5
        
        self.update_status(f"❌ 转换失败", self.colors['danger'])
        messagebox.showerror("❌ 错误", f"转换失败:\n\n{error_msg}")
        self.update_status("✅ 就绪，请选择文件开始转换", self.colors['text_light'])
    
    def word_to_pdf(self, word_file, output_dir):
        """Word 转 PDF"""
        file_name = Path(word_file).stem
        output_file = os.path.join(output_dir, f"{file_name}.pdf")
        
        # 方法1：尝试使用 docx2pdf（需要 Microsoft Word）
        try:
            from docx2pdf import convert
            convert(word_file, output_file)
            return output_file
        except Exception as e:
            error_msg = str(e)
            
            # 如果 docx2pdf 失败，尝试使用 comtypes 直接调用 Word COM
            try:
                import comtypes.client
                
                # 启动 Word
                word = comtypes.client.CreateObject('Word.Application')
                word.Visible = False
                
                # 打开文档
                doc = word.Documents.Open(os.path.abspath(word_file))
                
                # 保存为 PDF (格式代码 17 = wdFormatPDF)
                doc.SaveAs(os.path.abspath(output_file), FileFormat=17)
                doc.Close()
                word.Quit()
                
                return output_file
            except Exception as e2:
                raise Exception(f"Word转PDF失败。请确保系统已安装 Microsoft Word。\n\n错误详情：{str(e2)}")
    
    def pdf_to_word(self, pdf_file, output_dir):
        """PDF 转 Word - 优化版"""
        file_name = Path(pdf_file).stem
        output_file = os.path.join(output_dir, f"{file_name}.docx")
        
        # 方法1：使用 pdf2docx（更好的格式保留）
        try:
            from pdf2docx import Converter
            
            cv = Converter(pdf_file)
            
            # 优化参数配置
            cv.convert(
                output_file,
                start=0,
                end=None,
                pages=None,
                multi_processing=False,  # 禁用多进程，避免乱码
                cpu_count=1
            )
            cv.close()
            
            # 后处理：清理可能的乱码字符
            self._clean_docx_content(output_file)
            
            return output_file
            
        except Exception as e:
            # 如果 pdf2docx 失败，尝试备用方案
            try:
                return self._pdf_to_word_fallback(pdf_file, output_file)
            except Exception as e2:
                raise Exception(f"PDF转Word失败。\n\n错误详情：{str(e)}")
    
    def _clean_docx_content(self, docx_file):
        """清理Word文档中的乱码字符"""
        try:
            from docx import Document
            import re
            
            doc = Document(docx_file)
            
            # 常见乱码模式：随机字符串（包含大小写字母、数字、下划线）
            garbage_pattern = re.compile(r'\b[0-9a-fA-F]{20,}[a-zA-Z0-9_]{10,}\b')
            
            # 清理段落
            for paragraph in doc.paragraphs:
                if garbage_pattern.search(paragraph.text):
                    paragraph.text = garbage_pattern.sub('', paragraph.text)
            
            # 清理表格
            for table in doc.tables:
                for row in table.rows:
                    for cell in row.cells:
                        for paragraph in cell.paragraphs:
                            if garbage_pattern.search(paragraph.text):
                                paragraph.text = garbage_pattern.sub('', paragraph.text)
            
            doc.save(docx_file)
        except Exception as e:
            # 如果清理失败，不影响主流程
            pass
    
    def _pdf_to_word_fallback(self, pdf_file, output_file):
        """备用PDF转Word方法"""
        try:
            import fitz  # PyMuPDF
            from docx import Document
            from docx.shared import Pt, RGBColor
            
            # 打开PDF
            pdf = fitz.open(pdf_file)
            doc = Document()
            
            # 逐页提取文字
            for page_num in range(len(pdf)):
                page = pdf[page_num]
                text = page.get_text("text")
                
                # 添加到Word文档
                if text.strip():
                    lines = text.split('\n')
                    for line in lines:
                        if line.strip():
                            p = doc.add_paragraph(line)
                            # 设置字体
                            for run in p.runs:
                                run.font.size = Pt(11)
                                run.font.name = '微软雅黑'
                
                # 每页之间添加分页
                if page_num < len(pdf) - 1:
                    doc.add_page_break()
            
            pdf.close()
            doc.save(output_file)
            
            return output_file
        except Exception as e:
            raise Exception(f"备用转换方法也失败：{str(e)}")
    
    def update_status(self, message, color="black"):
        """更新状态标签"""
        self.status_label.config(text=message, fg=color)


def main():
    root = tk.Tk()
    app = ConverterGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
