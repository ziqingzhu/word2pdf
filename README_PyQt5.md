# Word PDF 转换工具 - PyQt5版本

## ✨ 重大更新

使用 **PyQt5** 完全重构了项目，彻底解决了进度条显示问题！

## 🎯 为什么重构为PyQt5？

### tkinter版本的问题
- ❌ `ttk.Progressbar` 在不同Windows系统上显示不一致
- ❌ 多线程更新GUI容易出现阻塞
- ❌ 事件循环机制不够健壮
- ❌ 进度条动画经常卡住不动

### PyQt5版本的优势
- ✅ **可靠的进度显示**：使用QThread和信号槽机制，进度条100%可靠
- ✅ **现代化界面**：Fusion风格，更美观专业
- ✅ **更好的多线程支持**：PyQt5的信号槽机制天生适合多线程
- ✅ **跨平台兼容性**：在所有Windows版本上表现一致
- ✅ **更强大的样式系统**：CSS样式表，界面更精美

## 📦 文件说明

```
word-pdf/
├── converter_pyqt5.py          # PyQt5版本主程序
├── requirements_pyqt5.txt      # PyQt5版本依赖
├── build_pyqt5.bat            # PyQt5版本打包脚本
├── converter.py               # tkinter版本（旧）
└── dist/
    ├── WordPDF转换工具-PyQt5.exe    # PyQt5版本（推荐）
    └── WordPDF转换工具.exe          # tkinter版本（旧）
```

## 🚀 快速开始

### 方式一：直接运行打包程序（推荐）

直接运行：
```
dist\WordPDF转换工具-PyQt5.exe
```

### 方式二：从源码运行

1. **安装依赖**
```bash
pip install -r requirements_pyqt5.txt
```

2. **运行程序**
```bash
python converter_pyqt5.py
```

3. **打包程序**
```bash
# 方式1：使用批处理脚本
build_pyqt5.bat

# 方式2：手动打包
pyinstaller --onefile --windowed --name="WordPDF转换工具-PyQt5" converter_pyqt5.py
```

## 💡 核心技术实现

### 1. 多线程架构

```python
class ConversionWorker(QThread):
    """转换工作线程"""
    progress = pyqtSignal(int)  # 进度信号
    status = pyqtSignal(str)    # 状态信号
    finished = pyqtSignal(str)  # 完成信号
    error = pyqtSignal(str)     # 错误信号
```

- 使用 `QThread` 在后台执行转换
- 使用信号（`pyqtSignal`）安全地更新GUI
- 主线程只负责UI渲染，不会阻塞

### 2. 进度更新机制

```python
# 在工作线程中发送进度信号
self.progress.emit(50)  # 更新为50%
self.status.emit("正在转换...")  # 更新状态文字

# 在主窗口中接收信号
self.worker.progress.connect(self.update_progress)
self.worker.status.connect(self.update_status)
```

- 工作线程通过信号发送进度
- 主窗口接收信号并更新UI
- 完全线程安全，不会出现阻塞

### 3. 样式系统

使用Qt样式表（类似CSS）定义界面：
```python
self.setStyleSheet("""
    QPushButton {
        background-color: #4CAF50;
        color: white;
        border-radius: 5px;
    }
    QProgressBar::chunk {
        background-color: #2196F3;
    }
""")
```

## 🎨 界面预览

### 主界面
- 顶部：大标题 + 副标题
- 转换类型：Word→PDF / PDF→Word 单选按钮
- 文件选择：文件路径输入框 + 浏览按钮
- 保存目录：目录路径输入框 + 浏览按钮
- 转换按钮：居中显示的绿色大按钮
- **进度区域**：进度条 + 状态文字（实时更新）

### 进度条特性
- ✅ **始终可见**：蓝色进度条，灰色背景槽
- ✅ **实时更新**：从0%平滑增长到100%
- ✅ **百分比显示**：进度条中央显示百分比数字
- ✅ **状态文字**：实时显示当前操作（如"正在启动Word..."）

## 📊 性能对比

| 特性 | tkinter版本 | PyQt5版本 |
|------|------------|----------|
| 进度条显示 | ❌ 经常不显示 | ✅ 100%可靠 |
| 进度更新 | ❌ 容易卡住 | ✅ 实时平滑 |
| 界面美观度 | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| 多线程支持 | ⭐⭐ | ⭐⭐⭐⭐⭐ |
| 打包体积 | 95 MB | 125 MB |
| 启动速度 | 快 | 中等 |

## 🔧 系统要求

- Windows 7/8/10/11（64位）
- 已安装 Microsoft Word（用于Word转PDF功能）
- 无需安装Python（使用打包好的exe）

## 📝 使用说明

1. **选择转换类型**
   - Word → PDF：将Word文档转换为PDF
   - PDF → Word：将PDF文档转换为Word

2. **选择文件**
   - 点击"浏览"按钮选择要转换的文件
   - 支持拖拽路径到输入框

3. **选择保存目录**
   - 点击"浏览"按钮选择保存位置
   - 默认保存到源文件所在目录

4. **开始转换**
   - 点击"✨ 开始转换"按钮
   - **观察进度条**：会从0%增长到100%
   - **查看状态文字**：显示当前操作进度

5. **转换完成**
   - 弹出成功提示框
   - 显示输出文件路径

## ⚠️ 注意事项

1. **Word转PDF需要安装Microsoft Word**
   - 程序会调用Word的COM接口
   - 支持Office 2010及以上版本

2. **转换过程中**
   - Word程序可能会短暂打开（后台运行）
   - 不要关闭转换窗口
   - 进度条会实时显示进度

3. **如果转换失败**
   - 检查是否安装了Microsoft Word
   - 检查文件是否被占用
   - 检查输出目录是否有写入权限

## 🆚 版本选择建议

### 推荐使用PyQt5版本（新）
- ✅ 进度条显示可靠
- ✅ 界面更现代美观
- ✅ 多线程更稳定

### 仍可使用tkinter版本（旧）
- ✅ 体积更小（95MB vs 125MB）
- ✅ 启动更快
- ❌ 进度条可能不显示

## 📞 技术支持

如果遇到问题：
1. 确保使用的是 `WordPDF转换工具-PyQt5.exe`
2. 检查系统是否安装了Microsoft Word
3. 尝试以管理员身份运行程序

---

**PyQt5版本彻底解决了进度条显示问题，强烈推荐使用！** 🎉

