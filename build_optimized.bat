@echo off
chcp 65001
echo ======================================
echo Word PDF 转换工具 - 优化打包（体积更小）
echo ======================================
echo.

echo [提示] 如果未安装UPX，可以下载：
echo https://github.com/upx/upx/releases
echo 下载后解压，将upx.exe放到Python目录或系统PATH中
echo.

echo [1/2] 使用优化配置打包...
pyinstaller converter_pyqt5_optimized.spec --clean

echo.
echo [2/2] 检查文件大小...
if exist "dist\WordPDF转换工具.exe" (
    powershell -Command "Get-Item 'dist\WordPDF转换工具.exe' | Select-Object Name, @{Name='Size(MB)';Expression={[math]::Round($_.Length/1MB, 2)}} | Format-List"
    echo.
    echo 打包完成！文件位置: dist\WordPDF转换工具.exe
) else (
    echo 打包失败！
)

echo.
pause

