# 🦷 نظام تصميم الابتسامة الذكي
## Smart Smile Design System — v1.0.0

**مطوّر بواسطة:** م. حسن صفوان حجار | شركة عقل رقمي

---

## 📋 متطلبات النظام
- Python 3.11 أو أحدث
- Windows 10/11
- ذاكرة وصول عشوائي: 4 GB كحد أدنى
- مساحة القرص: 2 GB (للمكتبات)

---

## 🚀 طريقة التشغيل السريعة

### الخطوة 1 — إعداد المشروع (مرة واحدة فقط)
```
setup.bat
```

### الخطوة 2 — تشغيل البرنامج
```
run.bat
```

---

## 📁 هيكل المشروع
```
SmileDesign/
├── main.py                  # نقطة البداية
├── requirements.txt         # المتطلبات
├── setup.bat                # إعداد تلقائي
├── run.bat                  # تشغيل
│
├── core/
│   ├── face_analyzer.py     # محرك تحليل الوجه (MediaPipe + OpenCV)
│   └── smile_simulator.py   # محرك محاكاة الأسنان
│
├── database/
│   └── db_manager.py        # إدارة SQLite
│
├── ui/
│   ├── main_window.py       # النافذة الرئيسية + Sidebar
│   ├── pages/
│   │   ├── dashboard_page.py    # لوحة التحكم
│   │   ├── patients_page.py     # المرضى
│   │   ├── sessions_page.py     # الجلسات
│   │   ├── analysis_page.py     # تحليل الوجه
│   │   ├── simulation_page.py   # محاكاة الابتسامة ⭐
│   │   ├── reports_page.py      # التقارير
│   │   └── settings_page.py     # الإعدادات
│   ├── dialogs/
│   │   └── patient_dialog.py    # نافذة إضافة/تعديل مريض
│   └── styles/
│       └── theme.py             # نظام الألوان الكامل
│
└── utils/
    └── app_config.py        # إعدادات التطبيق
```

---

## 🎨 التقنيات المستخدمة
| المكتبة | الاستخدام |
|---------|----------|
| PyQt6 | واجهة المستخدم |
| OpenCV | معالجة الصور |
| MediaPipe | تحليل الوجه وتحديد النقاط التشريحية |
| NumPy | العمليات الحسابية على الصور |
| SQLite | قاعدة البيانات المحلية |
| ReportLab | تصدير التقارير PDF |

---

## 📞 الدعم الفني
**شركة عقل رقمي | حلب، سوريا**
