@echo off
chcp 65001
echo ==============================
echo Word PDF 转换工具 - 打包脚本
echo ==============================
echo.

echo [1/3] 检查依赖...
python -m pip install --upgrade pip
pip install -r requirements.txt

echo.
echo [2/3] 开始打包...
pyinstaller --onefile --windowed --name="WordPDF转换工具" --icon=NONE --add-data "converter.py;." converter.py

echo.
echo [3/3] 打包完成！
echo.
echo 可执行文件位置: dist\WordPDF转换工具.exe
echo.
pause
