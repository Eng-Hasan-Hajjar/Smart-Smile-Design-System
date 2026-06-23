@echo off
chcp 65001 > nul
echo ========================================
echo  نظام تصميم الابتسامة الذكي — إعداد
echo ========================================
echo.
echo [1] إنشاء بيئة Python الافتراضية...
python -m venv venv
call venv\Scripts\activate.bat

echo [2] تحديث pip...
python -m pip install --upgrade pip

echo [3] تثبيت المتطلبات...
pip install -r requirements.txt

echo.
echo ========================================
echo  تم الإعداد بنجاح!
echo  لتشغيل البرنامج: run.bat
echo ========================================
pause
