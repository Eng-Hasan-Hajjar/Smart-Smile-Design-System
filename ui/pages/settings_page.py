"""
صفحة الإعدادات
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QLineEdit, QGroupBox, QFormLayout, QFrame, QMessageBox
)
from PyQt6.QtCore import Qt
from database.db_manager import DatabaseManager
from utils.app_config import AppConfig


class SettingsPage(QWidget):
    def __init__(self, db: DatabaseManager, config: AppConfig):
        super().__init__()
        self.db = db
        self.config = config
        self._build_ui()
        self._load_settings()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(60, 32, 60, 32)
        layout.setSpacing(20)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        title = QLabel("⚙️  إعدادات التطبيق")
        title.setStyleSheet("font-size: 20px; font-weight: bold; color: #0F6E56; background: transparent;")
        layout.addWidget(title)

        sep = QFrame()
        sep.setFrameShape(QFrame.Shape.HLine)
        sep.setStyleSheet("color: #E0E7E4;")
        layout.addWidget(sep)

        # معلومات العيادة
        clinic_group = QGroupBox("🏥  معلومات العيادة")
        clinic_layout = QFormLayout(clinic_group)
        clinic_layout.setSpacing(12)

        self.clinic_name = QLineEdit()
        self.clinic_name.setMinimumHeight(38)
        clinic_layout.addRow("اسم العيادة:", self.clinic_name)

        self.doctor_name = QLineEdit()
        self.doctor_name.setMinimumHeight(38)
        clinic_layout.addRow("اسم الطبيب:", self.doctor_name)

        self.doctor_phone = QLineEdit()
        self.doctor_phone.setMinimumHeight(38)
        clinic_layout.addRow("هاتف العيادة:", self.doctor_phone)

        self.doctor_address = QLineEdit()
        self.doctor_address.setMinimumHeight(38)
        clinic_layout.addRow("عنوان العيادة:", self.doctor_address)

        layout.addWidget(clinic_group)

        # معلومات قاعدة البيانات
        db_group = QGroupBox("🗄️  قاعدة البيانات")
        db_layout = QFormLayout(db_group)
        db_layout.setSpacing(12)

        from utils.app_config import AppConfig as AC
        db_path = str(AC.get_data_dir() / "smiledesign.db")
        db_lbl = QLabel(db_path)
        db_lbl.setObjectName("label_muted")
        db_lbl.setWordWrap(True)
        db_layout.addRow("مسار قاعدة البيانات:", db_lbl)

        stats = self.db.get_dashboard_stats()
        db_layout.addRow("عدد المرضى:", QLabel(str(stats["total_patients"])))
        db_layout.addRow("عدد الجلسات:", QLabel(str(stats["total_sessions"])))

        layout.addWidget(db_group)

        # معلومات التطبيق
        about_group = QGroupBox("ℹ️  عن التطبيق")
        about_layout = QFormLayout(about_group)
        about_layout.addRow("الإصدار:", QLabel(AppConfig.APP_VERSION))
        about_layout.addRow("المطوّر:", QLabel(AppConfig.DEVELOPER))
        about_layout.addRow("الشركة:", QLabel("عقل رقمي — Aql Raqami"))
        layout.addWidget(about_group)

        # أزرار
        btn_row = QHBoxLayout()
        btn_row.addStretch()
        btn_save = QPushButton("💾  حفظ الإعدادات")
        btn_save.setFixedHeight(40)
        btn_save.setMinimumWidth(160)
        btn_save.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_save.clicked.connect(self._save_settings)
        btn_row.addWidget(btn_save)
        layout.addLayout(btn_row)

        self.status_label = QLabel("")
        self.status_label.setObjectName("label_muted")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.status_label)

    def _load_settings(self):
        self.clinic_name.setText(self.config.get("clinic_name", ""))
        self.doctor_name.setText(self.config.get("doctor_name", ""))
        self.doctor_phone.setText(self.config.get("doctor_phone", ""))
        self.doctor_address.setText(self.config.get("doctor_address", ""))

    def _save_settings(self):
        self.config.set("clinic_name", self.clinic_name.text().strip())
        self.config.set("doctor_name", self.doctor_name.text().strip())
        self.config.set("doctor_phone", self.doctor_phone.text().strip())
        self.config.set("doctor_address", self.doctor_address.text().strip())
        self.status_label.setText("✅ تم حفظ الإعدادات بنجاح")
