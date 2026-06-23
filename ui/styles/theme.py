"""
نظام الألوان والتصميم العام للتطبيق
"""

MAIN_STYLESHEET = """
/* ─── عام ─── */
* {
    font-family: "Cairo", "Segoe UI", Arial;
    outline: none;
}

QMainWindow, QWidget {
    background-color: #F0F4F2;
    color: #1A1A1A;
    font-size: 13px;
}

/* ─── الشريط الجانبي ─── */
#sidebar {
    background-color: #0F6E56;
    border: none;
    min-width: 220px;
    max-width: 220px;
}

#sidebar_logo_label {
    color: #FFFFFF;
    font-size: 14px;
    font-weight: bold;
    padding: 8px 0;
}

#sidebar_sub_label {
    color: #A8D5C5;
    font-size: 10px;
}

#sidebar_btn {
    background: transparent;
    color: #C8E8DF;
    border: none;
    border-radius: 10px;
    padding: 12px 16px;
    text-align: right;
    font-size: 13px;
    margin: 2px 10px;
}

#sidebar_btn:hover {
    background-color: rgba(255,255,255,0.12);
    color: #FFFFFF;
}

#sidebar_btn:checked, #sidebar_btn_active {
    background-color: rgba(255,255,255,0.22);
    color: #FFFFFF;
    font-weight: bold;
    border-right: 3px solid #FFFFFF;
}

#sidebar_divider {
    background-color: rgba(255,255,255,0.15);
    max-height: 1px;
    margin: 8px 16px;
}

/* ─── الشريط العلوي ─── */
#topbar {
    background-color: #FFFFFF;
    border-bottom: 1px solid #E0E7E4;
    min-height: 60px;
    max-height: 60px;
}

#page_title {
    font-size: 18px;
    font-weight: bold;
    color: #0F6E56;
}

#clinic_label {
    font-size: 12px;
    color: #6B7280;
}

/* ─── بطاقات الإحصاء ─── */
#stat_card {
    background-color: #FFFFFF;
    border-radius: 14px;
    border: 1px solid #E8EFed;
    padding: 6px;
}

#stat_card:hover {
    border: 1px solid #0F6E56;
}

#stat_value {
    font-size: 32px;
    font-weight: bold;
    color: #0F6E56;
}

#stat_label {
    font-size: 12px;
    color: #6B7280;
}

#stat_icon {
    font-size: 28px;
}

/* ─── جدول المرضى ─── */
QTableWidget {
    background-color: #FFFFFF;
    border: 1px solid #E8EFed;
    border-radius: 12px;
    gridline-color: #F0F4F2;
    selection-background-color: #E1F5EE;
    selection-color: #0F6E56;
    font-size: 13px;
    outline: none;
}

QTableWidget::item {
    padding: 10px 14px;
    border-bottom: 1px solid #F5F5F5;
}

QTableWidget::item:selected {
    background-color: #E1F5EE;
    color: #0A4F3E;
}

QHeaderView::section {
    background-color: #0F6E56;
    color: #FFFFFF;
    font-weight: bold;
    padding: 10px 14px;
    border: none;
    font-size: 13px;
}

QHeaderView::section:first {
    border-radius: 0;
}

/* ─── حقول الإدخال ─── */
QLineEdit, QTextEdit, QComboBox, QDateEdit, QSpinBox {
    background-color: #FFFFFF;
    border: 1.5px solid #D1D5DB;
    border-radius: 8px;
    padding: 8px 12px;
    font-size: 13px;
    color: #1A1A1A;
    selection-background-color: #E1F5EE;
}

QLineEdit:focus, QTextEdit:focus, QComboBox:focus,
QDateEdit:focus, QSpinBox:focus {
    border-color: #0F6E56;
    background-color: #FAFFFE;
}

QLineEdit:hover, QTextEdit:hover, QComboBox:hover {
    border-color: #1D9E75;
}

QComboBox::drop-down {
    border: none;
    width: 30px;
}

QComboBox::down-arrow {
    image: none;
    border-left: 4px solid transparent;
    border-right: 4px solid transparent;
    border-top: 6px solid #0F6E56;
    margin-right: 8px;
}

QComboBox QAbstractItemView {
    background: #FFFFFF;
    border: 1.5px solid #0F6E56;
    border-radius: 8px;
    selection-background-color: #E1F5EE;
    selection-color: #0F6E56;
    padding: 4px;
}

/* ─── الأزرار ─── */
QPushButton {
    background-color: #0F6E56;
    color: #FFFFFF;
    border: none;
    border-radius: 8px;
    padding: 9px 20px;
    font-size: 13px;
    font-weight: bold;
    min-height: 36px;
}

QPushButton:hover {
    background-color: #1D9E75;
}

QPushButton:pressed {
    background-color: #0A4F3E;
}

QPushButton:disabled {
    background-color: #B0C4BB;
    color: #E0E0E0;
}

#btn_secondary {
    background-color: #FFFFFF;
    color: #0F6E56;
    border: 1.5px solid #0F6E56;
}

#btn_secondary:hover {
    background-color: #E1F5EE;
}

#btn_danger {
    background-color: #DC2626;
}

#btn_danger:hover {
    background-color: #B91C1C;
}

#btn_icon {
    background-color: transparent;
    color: #0F6E56;
    border: none;
    padding: 4px;
    font-size: 20px;
    min-height: 32px;
    min-width: 32px;
    border-radius: 6px;
}

#btn_icon:hover {
    background-color: #E1F5EE;
}

/* ─── شريط البحث ─── */
#search_box {
    background-color: #F5F7F6;
    border: 1.5px solid #E0E7E4;
    border-radius: 20px;
    padding: 8px 16px;
    font-size: 13px;
    min-width: 260px;
}

#search_box:focus {
    border-color: #0F6E56;
    background-color: #FFFFFF;
}

/* ─── التبويبات ─── */
QTabWidget::pane {
    border: 1px solid #E0E7E4;
    border-radius: 10px;
    background: #FFFFFF;
    top: -1px;
}

QTabBar::tab {
    background: #F0F4F2;
    color: #6B7280;
    border: 1px solid #E0E7E4;
    border-bottom: none;
    padding: 10px 22px;
    font-size: 13px;
    margin-left: 2px;
    border-top-left-radius: 8px;
    border-top-right-radius: 8px;
}

QTabBar::tab:selected {
    background: #FFFFFF;
    color: #0F6E56;
    font-weight: bold;
    border-bottom: 2px solid #0F6E56;
}

QTabBar::tab:hover:!selected {
    background: #E8F4F0;
    color: #0F6E56;
}

/* ─── شريط التمرير ─── */
QScrollBar:vertical {
    background: #F0F4F2;
    width: 8px;
    border-radius: 4px;
    margin: 0;
}

QScrollBar::handle:vertical {
    background: #B0C9BF;
    border-radius: 4px;
    min-height: 40px;
}

QScrollBar::handle:vertical:hover {
    background: #0F6E56;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0;
}

QScrollBar:horizontal {
    background: #F0F4F2;
    height: 8px;
    border-radius: 4px;
}

QScrollBar::handle:horizontal {
    background: #B0C9BF;
    border-radius: 4px;
    min-width: 40px;
}

/* ─── نوافذ الحوار ─── */
QDialog {
    background-color: #FFFFFF;
    border-radius: 14px;
}

#dialog_title {
    font-size: 16px;
    font-weight: bold;
    color: #0F6E56;
}

/* ─── تسميات ─── */
QLabel {
    color: #1A1A1A;
    background: transparent;
}

#label_field {
    color: #374151;
    font-size: 12px;
    font-weight: bold;
}

#label_muted {
    color: #6B7280;
    font-size: 12px;
}

/* ─── Splitter ─── */
QSplitter::handle {
    background: #E0E7E4;
    width: 2px;
}

/* ─── GroupBox ─── */
QGroupBox {
    background: #FFFFFF;
    border: 1.5px solid #E0E7E4;
    border-radius: 10px;
    margin-top: 16px;
    padding: 12px;
    font-weight: bold;
    color: #0F6E56;
    font-size: 13px;
}

QGroupBox::title {
    subcontrol-origin: margin;
    subcontrol-position: top right;
    padding: 0 10px;
    right: 16px;
}

/* ─── ProgressBar ─── */
QProgressBar {
    background: #E8EFed;
    border: none;
    border-radius: 6px;
    height: 8px;
    text-align: center;
    font-size: 11px;
}

QProgressBar::chunk {
    background: #0F6E56;
    border-radius: 6px;
}

/* ─── Tooltip ─── */
QToolTip {
    background: #0F6E56;
    color: #FFFFFF;
    border: none;
    border-radius: 6px;
    padding: 6px 10px;
    font-size: 12px;
}

/* ─── Frame card ─── */
#card_frame {
    background: #FFFFFF;
    border: 1px solid #E8EFed;
    border-radius: 14px;
}

/* ─── Slider ─── */
QSlider::groove:horizontal {
    background: #E0E7E4;
    height: 6px;
    border-radius: 3px;
}

QSlider::handle:horizontal {
    background: #0F6E56;
    border: none;
    width: 18px;
    height: 18px;
    margin: -6px 0;
    border-radius: 9px;
}

QSlider::sub-page:horizontal {
    background: #1D9E75;
    border-radius: 3px;
}

/* ─── Status Bar ─── */
QStatusBar {
    background: #FFFFFF;
    border-top: 1px solid #E0E7E4;
    color: #6B7280;
    font-size: 11px;
    padding: 4px 12px;
}

/* ─── CheckBox ─── */
QCheckBox {
    spacing: 8px;
    font-size: 13px;
}

QCheckBox::indicator {
    width: 18px;
    height: 18px;
    border: 1.5px solid #D1D5DB;
    border-radius: 5px;
    background: white;
}

QCheckBox::indicator:checked {
    background: #0F6E56;
    border-color: #0F6E56;
    image: none;
}

/* ─── RadioButton ─── */
QRadioButton {
    spacing: 8px;
    font-size: 13px;
}

QRadioButton::indicator {
    width: 18px;
    height: 18px;
    border: 1.5px solid #D1D5DB;
    border-radius: 9px;
    background: white;
}

QRadioButton::indicator:checked {
    background: #0F6E56;
    border-color: #0F6E56;
}

/* ─── MessageBox ─── */
QMessageBox {
    background: #FFFFFF;
}

QMessageBox QPushButton {
    min-width: 80px;
}
"""
