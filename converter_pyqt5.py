#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Word PDF 转换工具 - PyQt5版本
支持 Word 转 PDF 和 PDF 转 Word
现代化界面 + 可靠的进度显示
"""

import os
import sys
from pathlib import Path
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QPushButton, QLineEdit, 
                             QFileDialog, QMessageBox, QProgressBar, QRadioButton,
                             QButtonGroup, QGroupBox)
from PyQt5.QtCore import Qt, QThread, pyqtSignal
from PyQt5.QtGui import QFont, QIcon

class ConversionWorker(QThread):
    """转换工作线程"""
    progress = pyqtSignal(int)  # 进度信号
    status = pyqtSignal(str)    # 状态信号
    finished = pyqtSignal(str)  # 完成信号
    error = pyqtSignal(str)     # 错误信号
    
    def __init__(self, file_path, output_dir, convert_type):
        super().__init__()
        self.file_path = file_path
        self.output_dir = output_dir
        self.convert_type = convert_type
        self._is_running = True  # 运行标志
    
    def stop(self):
        """停止线程"""
        self._is_running = False
        self.quit()
        self.wait()
    
    def run(self):
        """执行转换"""
        try:
            if not self._is_running:
                return
            
            # 模拟进度更新
            self.status.emit("正在准备转换...")
            self.progress.emit(10)
            
            if not self._is_running:
                return
            
            if self.convert_type == "word_to_pdf":
                output_file = self.word_to_pdf(self.file_path, self.output_dir)
            else:
                output_file = self.pdf_to_word(self.file_path, self.output_dir)
            
            if self._is_running:
                self.progress.emit(100)
                self.finished.emit(output_file)
            
        except Exception as e:
            if self._is_running:
                self.error.emit(str(e))
    
    def word_to_pdf(self, word_file, output_dir):
        """Word 转 PDF"""
        file_name = Path(word_file).stem
        output_file = os.path.join(output_dir, f"{file_name}.pdf")
        
        self.status.emit("正在调用 Microsoft Word...")
        self.progress.emit(30)
        
        # 方法1：尝试使用 docx2pdf
        try:
            from docx2pdf import convert
            self.status.emit("正在转换为 PDF...")
            self.progress.emit(50)
            convert(word_file, output_file)
            self.progress.emit(90)
            return output_file
        except Exception as e:
            # 方法2：使用 comtypes
            try:
                import comtypes.client
                
                self.status.emit("正在启动 Word...")
                word = comtypes.client.CreateObject('Word.Application')
                word.Visible = False
                
                self.progress.emit(40)
                self.status.emit("正在打开文档...")
                doc = word.Documents.Open(os.path.abspath(word_file))
                
                self.progress.emit(60)
                self.status.emit("正在保存为 PDF...")
                doc.SaveAs(os.path.abspath(output_file), FileFormat=17)
                
                self.progress.emit(80)
                doc.Close()
                word.Quit()
                
                return output_file
            except Exception as e2:
                raise Exception(f"Word转PDF失败。请确保系统已安装 Microsoft Word。\n\n错误详情：{str(e2)}")
    
    def pdf_to_word(self, pdf_file, output_dir):
        """PDF 转 Word"""
        file_name = Path(pdf_file).stem
        output_file = os.path.join(output_dir, f"{file_name}.docx")
        
        self.status.emit("正在读取 PDF...")
        self.progress.emit(20)
        
        try:
            from pdf2docx import Converter
            
            self.status.emit("正在转换...")
            self.progress.emit(40)
            
            cv = Converter(pdf_file)
            cv.convert(output_file, start=0, end=None, pages=None,
                      multi_processing=False, cpu_count=1)
            
            self.progress.emit(80)
            cv.close()
            
            self.status.emit("正在清理文档...")
            self._clean_docx_content(output_file)
            
            return output_file
            
        except Exception as e:
            # 备用方案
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
            garbage_pattern = re.compile(r'\b[0-9a-fA-F]{20,}[a-zA-Z0-9_]{10,}\b')
            
            for paragraph in doc.paragraphs:
                if garbage_pattern.search(paragraph.text):
                    paragraph.text = garbage_pattern.sub('', paragraph.text)
            
            for table in doc.tables:
                for row in table.rows:
                    for cell in row.cells:
                        for paragraph in cell.paragraphs:
                            if garbage_pattern.search(paragraph.text):
                                paragraph.text = garbage_pattern.sub('', paragraph.text)
            
            doc.save(docx_file)
        except:
            pass
    
    def _pdf_to_word_fallback(self, pdf_file, output_file):
        """备用PDF转Word方法"""
        import fitz
        from docx import Document
        from docx.shared import Pt
        
        self.status.emit("使用备用方案转换...")
        self.progress.emit(50)
        
        pdf = fitz.open(pdf_file)
        doc = Document()
        
        total_pages = len(pdf)
        for page_num in range(total_pages):
            page = pdf[page_num]
            text = page.get_text("text")
            
            if text.strip():
                lines = text.split('\n')
                for line in lines:
                    if line.strip():
                        p = doc.add_paragraph(line)
                        for run in p.runs:
                            run.font.size = Pt(11)
                            run.font.name = '微软雅黑'
            
            if page_num < total_pages - 1:
                doc.add_page_break()
            
            # 更新进度
            progress = 50 + int((page_num + 1) / total_pages * 40)
            self.progress.emit(progress)
        
        pdf.close()
        doc.save(output_file)
        
        return output_file


class ConverterWindow(QMainWindow):
    """主窗口"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.worker = None
    
    def init_ui(self):
        """初始化界面"""
        self.setWindowTitle("📄 Word PDF 转换工具")
        self.setGeometry(100, 100, 700, 500)
        self.setStyleSheet("""
            QMainWindow {
                background-color: #F5F7FA;
            }
            QGroupBox {
                background-color: white;
                border: 1px solid #E0E0E0;
                border-radius: 5px;
                margin-top: 10px;
                padding: 15px;
                font-weight: bold;
            }
            QGroupBox::title {
                color: #333333;
            }
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 12px 40px;
                font-size: 14px;
                font-weight: bold;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
            QPushButton:disabled {
                background-color: #cccccc;
            }
            QLineEdit {
                padding: 8px;
                border: 1px solid #E0E0E0;
                border-radius: 3px;
                background-color: white;
            }
            QProgressBar {
                border: 2px solid #E0E0E0;
                border-radius: 5px;
                text-align: center;
                background-color: #F0F0F0;
            }
            QProgressBar::chunk {
                background-color: #2196F3;
                border-radius: 3px;
            }
        """)
        
        # 中心窗口部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 主布局
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(30, 30, 30, 30)
        main_layout.setSpacing(20)
        
        # 标题
        title = QLabel("📄 Word & PDF 转换工具")
        title.setFont(QFont("微软雅黑", 20, QFont.Bold))
        title.setStyleSheet("color: #2196F3; background-color: transparent;")
        title.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title)
        
        subtitle = QLabel("专业、快速、易用")
        subtitle.setFont(QFont("微软雅黑", 10))
        subtitle.setStyleSheet("color: #666666; background-color: transparent;")
        subtitle.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(subtitle)
        
        # 转换类型选择
        type_group = QGroupBox("选择转换类型")
        type_layout = QHBoxLayout()
        
        self.radio_word_to_pdf = QRadioButton("📝 Word → PDF")
        self.radio_word_to_pdf.setChecked(True)
        self.radio_word_to_pdf.setFont(QFont("微软雅黑", 11))
        
        self.radio_pdf_to_word = QRadioButton("📊 PDF → Word")
        self.radio_pdf_to_word.setFont(QFont("微软雅黑", 11))
        
        type_layout.addWidget(self.radio_word_to_pdf)
        type_layout.addWidget(self.radio_pdf_to_word)
        type_layout.addStretch()
        type_group.setLayout(type_layout)
        main_layout.addWidget(type_group)
        
        # 文件选择
        file_group = QGroupBox("选择文件")
        file_layout = QVBoxLayout()
        
        file_input_layout = QHBoxLayout()
        self.file_input = QLineEdit()
        self.file_input.setPlaceholderText("请选择要转换的文件...")
        self.file_input.setReadOnly(True)
        
        self.browse_file_btn = QPushButton("📁 浏览")
        self.browse_file_btn.setStyleSheet("background-color: #2196F3; padding: 8px 20px;")
        self.browse_file_btn.clicked.connect(self.browse_file)
        
        file_input_layout.addWidget(self.file_input)
        file_input_layout.addWidget(self.browse_file_btn)
        file_layout.addLayout(file_input_layout)
        file_group.setLayout(file_layout)
        main_layout.addWidget(file_group)
        
        # 输出目录选择
        output_group = QGroupBox("保存目录")
        output_layout = QVBoxLayout()
        
        output_input_layout = QHBoxLayout()
        self.output_input = QLineEdit()
        self.output_input.setPlaceholderText("请选择保存目录...")
        self.output_input.setReadOnly(True)
        
        self.browse_output_btn = QPushButton("📁 浏览")
        self.browse_output_btn.setStyleSheet("background-color: #2196F3; padding: 8px 20px;")
        self.browse_output_btn.clicked.connect(self.browse_output)
        
        output_input_layout.addWidget(self.output_input)
        output_input_layout.addWidget(self.browse_output_btn)
        output_layout.addLayout(output_input_layout)
        output_group.setLayout(output_layout)
        main_layout.addWidget(output_group)
        
        # 转换按钮
        self.convert_btn = QPushButton("✨ 开始转换")
        self.convert_btn.clicked.connect(self.start_conversion)
        main_layout.addWidget(self.convert_btn, alignment=Qt.AlignCenter)
        
        # 进度条
        progress_group = QGroupBox("转换进度")
        progress_layout = QVBoxLayout()
        
        self.progress_bar = QProgressBar()
        self.progress_bar.setMinimum(0)
        self.progress_bar.setMaximum(100)
        self.progress_bar.setValue(0)
        self.progress_bar.setTextVisible(True)
        self.progress_bar.setMinimumHeight(30)
        
        self.status_label = QLabel("✅ 就绪，请选择文件开始转换")
        self.status_label.setFont(QFont("微软雅黑", 9))
        self.status_label.setStyleSheet("color: #666666; background-color: transparent;")
        
        progress_layout.addWidget(self.progress_bar)
        progress_layout.addWidget(self.status_label)
        progress_group.setLayout(progress_layout)
        main_layout.addWidget(progress_group)
        
        main_layout.addStretch()
    
    def browse_file(self):
        """浏览选择文件"""
        if self.radio_word_to_pdf.isChecked():
            file_filter = "Word 文件 (*.docx *.doc);;所有文件 (*.*)"
            title = "选择 Word 文件"
        else:
            file_filter = "PDF 文件 (*.pdf);;所有文件 (*.*)"
            title = "选择 PDF 文件"
        
        file_path, _ = QFileDialog.getOpenFileName(self, title, "", file_filter)
        
        if file_path:
            self.file_input.setText(file_path)
            # 自动设置输出目录
            if not self.output_input.text():
                self.output_input.setText(os.path.dirname(file_path))
    
    def browse_output(self):
        """浏览选择输出目录"""
        directory = QFileDialog.getExistingDirectory(self, "选择保存目录")
        if directory:
            self.output_input.setText(directory)
    
    def start_conversion(self):
        """开始转换"""
        file_path = self.file_input.text()
        output_dir = self.output_input.text()
        
        # 验证输入
        if not file_path:
            QMessageBox.warning(self, "警告", "请选择要转换的文件！")
            return
        
        if not output_dir:
            QMessageBox.warning(self, "警告", "请选择保存目录！")
            return
        
        if not os.path.exists(file_path):
            QMessageBox.critical(self, "错误", "选择的文件不存在！")
            return
        
        if not os.path.exists(output_dir):
            QMessageBox.critical(self, "错误", "保存目录不存在！")
            return
        
        # 禁用控件
        self.convert_btn.setEnabled(False)
        self.browse_file_btn.setEnabled(False)
        self.browse_output_btn.setEnabled(False)
        
        # 重置进度
        self.progress_bar.setValue(0)
        self.status_label.setText("⏳ 正在准备转换...")
        
        # 创建工作线程
        convert_type = "word_to_pdf" if self.radio_word_to_pdf.isChecked() else "pdf_to_word"
        self.worker = ConversionWorker(file_path, output_dir, convert_type)
        
        # 连接信号
        self.worker.progress.connect(self.update_progress)
        self.worker.status.connect(self.update_status)
        self.worker.finished.connect(self.conversion_finished)
        self.worker.error.connect(self.conversion_error)
        
        # 启动线程
        self.worker.start()
    
    def update_progress(self, value):
        """更新进度条"""
        self.progress_bar.setValue(value)
    
    def update_status(self, text):
        """更新状态文本"""
        self.status_label.setText(f"⏳ {text}")
    
    def conversion_finished(self, output_file):
        """转换完成"""
        self.progress_bar.setValue(100)
        self.status_label.setText("✅ 转换成功！")
        
        QMessageBox.information(self, "✅ 成功", 
                               f"转换完成！\n\n文件已保存至:\n{output_file}")
        
        # 重置界面
        self.reset_ui()
    
    def conversion_error(self, error_msg):
        """转换失败"""
        self.status_label.setText("❌ 转换失败")
        QMessageBox.critical(self, "❌ 错误", f"转换失败:\n\n{error_msg}")
        
        # 重置界面
        self.reset_ui()
    
    def reset_ui(self):
        """重置界面"""
        self.convert_btn.setEnabled(True)
        self.browse_file_btn.setEnabled(True)
        self.browse_output_btn.setEnabled(True)
        self.progress_bar.setValue(0)
        self.status_label.setText("✅ 就绪，请选择文件开始转换")
    
    def closeEvent(self, event):
        """窗口关闭事件"""
        # 如果有正在运行的线程，先停止它
        if self.worker and self.worker.isRunning():
            reply = QMessageBox.question(
                self, '确认退出',
                '转换正在进行中，确定要退出吗？',
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No
            )
            
            if reply == QMessageBox.Yes:
                self.worker.stop()
                event.accept()
            else:
                event.ignore()
        else:
            event.accept()
        
        # 清理线程
        if self.worker:
            self.worker.stop()
        
        # 确保应用程序完全退出
        QApplication.quit()


def main():
    app = QApplication(sys.argv)
    app.setStyle('Fusion')  # 使用Fusion样式
    
    # 设置应用程序在最后一个窗口关闭时退出
    app.setQuitOnLastWindowClosed(True)
    
    window = ConverterWindow()
    window.show()
    
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()

