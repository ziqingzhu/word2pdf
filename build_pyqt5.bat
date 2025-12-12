@echo off
chcp 65001
echo ==============================
echo Word PDF 转换工具 - PyQt5版本打包
echo ==============================
echo.

echo [1/3] 安装依赖...
pip install -r requirements_pyqt5.txt

echo.
echo [2/3] 开始打包...
pyinstaller --onefile --windowed --name="WordPDF转换工具-PyQt5" converter_pyqt5.py

echo.
echo [3/3] 打包完成！
echo.
echo 可执行文件位置: dist\WordPDF转换工具-PyQt5.exe
echo.
pause

