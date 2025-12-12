# Word PDF 转换工具

一个简单易用的 Windows 文档转换工具，支持 Word 与 PDF 格式的双向转换，无需安装，开箱即用。

## ✨ 功能特性

- ✅ **Word 转 PDF**: 支持将 .docx、.doc 文件转换为 PDF
- ✅ **PDF 转 Word**: 支持将 PDF 文件转换为 .docx 格式
- ✅ **图形界面**: 友好的 GUI 操作界面
- ✅ **绿色便携**: 单文件可执行程序，无需安装
- ✅ **简单易用**: 选择文件 → 点击转换 → 完成

## 🚀 快速开始

### 使用已打包的程序（推荐）

1. 双击运行 `WordPDF转换工具.exe`
2. 选择转换类型（Word转PDF 或 PDF转Word）
3. 点击"浏览"选择要转换的文件
4. 选择保存目录（默认为原文件所在目录）
5. 点击"开始转换"按钮
6. 等待转换完成

### 从源码运行

#### 环境要求

- Windows 操作系统
- Python 3.7 或更高版本

#### 安装依赖

```powershell
pip install -r requirements.txt
```

#### 运行程序

```powershell
python converter.py
```

## 📦 打包成可执行文件

### 方法一：使用打包脚本（推荐）

双击运行 `build.bat`，脚本会自动完成以下步骤：
1. 安装/更新依赖
2. 使用 PyInstaller 打包
3. 生成单文件可执行程序

打包完成后，可执行文件位于 `dist\WordPDF转换工具.exe`

### 方法二：手动打包

```powershell
# 安装依赖
pip install -r requirements.txt

# 打包
pyinstaller --onefile --windowed --name="WordPDF转换工具" converter.py
```

## 📝 技术说明

### 核心依赖

- **docx2pdf**: Word 转 PDF（基于 Windows COM 组件）
- **pdf2docx**: PDF 转 Word（基于 PyMuPDF）
- **tkinter**: GUI 界面（Python 标准库）
- **PyInstaller**: 打包工具

### 转换说明

#### Word 转 PDF
- 优先使用 `docx2pdf` 库，失败后自动切换到 `comtypes` 直接调用 Word COM
- 需要系统安装有 Microsoft Word（Office 2010 及以上版本）
- 支持完美保留格式、样式、图片、表格等所有元素
- 双重备用机制，更稳定可靠

#### PDF 转 Word
- 使用 `pdf2docx` 库，基于 PyMuPDF 进行解析
- 不依赖 Microsoft Word
- 已优化转换参数，最大程度保留文档布局和格式
- 禁用多进程以避免乱码问题
- 对于扫描版 PDF 或复杂图表，转换后可能需要微调

## 🛠️ 项目结构

```
word-pdf/
├── converter.py        # 主程序文件
├── requirements.txt    # Python 依赖
├── build.bat          # 打包脚本
├── README.md          # 说明文档
└── dist/              # 打包输出目录（运行 build.bat 后生成）
    └── WordPDF转换工具.exe
```

## ⚠️ 注意事项

1. **Word 转 PDF 功能**需要系统安装 Microsoft Word
2. PDF 转 Word 的效果取决于原 PDF 的结构，复杂布局可能需要手动调整
3. 首次使用建议先用测试文件验证转换效果
4. 转换大文件时请耐心等待，期间程序可能无响应属于正常现象

## 🐛 常见问题

### Q: Word 转 PDF 提示错误？
A: 请确保系统已安装 Microsoft Word，并且 Word 没有正在运行的实例占用

### Q: PDF 转 Word 后格式不对？
A: pdf2docx 会尽力保留格式，但复杂的 PDF（如扫描件、特殊字体）可能需要手动调整

### Q: 打包后的 exe 文件很大？
A: PyInstaller 会打包 Python 解释器和所有依赖，文件大小正常在 50-100MB

## 📄 开源协议

MIT License

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

---

**Enjoy! 🎉**
