"""
نافذة إضافة / تعديل مريض
"""

from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QComboBox, QDateEdit, QTextEdit, QPushButton, QFormLayout,
    QFrame, QGridLayout
)
from PyQt6.QtCore import Qt, QDate
from PyQt6.QtGui import QFont


class PatientDialog(QDialog):
    def __init__(self, parent=None, patient_data: dict = None):
        super().__init__(parent)
        self.patient_data = patient_data or {}
        self.is_edit = bool(patient_data)
        self._build_ui()
        self._fill_data()
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.setMinimumWidth(520)
        self.setWindowTitle("تعديل بيانات المريض" if self.is_edit else "إضافة مريض جديد")

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 20, 24, 20)
        layout.setSpacing(16)

        # العنوان
        title = QLabel("✏️  تعديل بيانات المريض" if self.is_edit else "➕  إضافة مريض جديد")
        title.setObjectName("dialog_title")
        layout.addWidget(title)

        sep = QFrame()
        sep.setFrameShape(QFrame.Shape.HLine)
        sep.setStyleSheet("color: #E0E7E4;")
        layout.addWidget(sep)

        # الحقول
        grid = QGridLayout()
        grid.setSpacing(12)
        grid.setVerticalSpacing(8)

        # الاسم الكامل
        grid.addWidget(self._lbl("الاسم الكامل *"), 0, 0)
        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText("أدخل الاسم الكامل للمريض")
        self.name_edit.setMinimumHeight(38)
        grid.addWidget(self.name_edit, 1, 0)

        # رقم الهاتف
        grid.addWidget(self._lbl("رقم الهاتف"), 0, 1)
        self.phone_edit = QLineEdit()
        self.phone_edit.setPlaceholderText("مثال: 0991234567")
        self.phone_edit.setMinimumHeight(38)
        grid.addWidget(self.phone_edit, 1, 1)

        # الجنس
        grid.addWidget(self._lbl("الجنس"), 2, 0)
        self.gender_combo = QComboBox()
        self.gender_combo.addItems(["", "ذكر", "أنثى"])
        self.gender_combo.setMinimumHeight(38)
        grid.addWidget(self.gender_combo, 3, 0)

        # تاريخ الميلاد
        grid.addWidget(self._lbl("تاريخ الميلاد"), 2, 1)
        self.birth_date = QDateEdit()
        self.birth_date.setCalendarPopup(True)
        self.birth_date.setDate(QDate(1990, 1, 1))
        self.birth_date.setDisplayFormat("yyyy-MM-dd")
        self.birth_date.setMinimumHeight(38)
        grid.addWidget(self.birth_date, 3, 1)

        # العنوان
        grid.addWidget(self._lbl("العنوان"), 4, 0, 1, 2)
        self.address_edit = QLineEdit()
        self.address_edit.setPlaceholderText("المدينة، الحي...")
        self.address_edit.setMinimumHeight(38)
        grid.addWidget(self.address_edit, 5, 0, 1, 2)

        # ملاحظات
        grid.addWidget(self._lbl("ملاحظات"), 6, 0, 1, 2)
        self.notes_edit = QTextEdit()
        self.notes_edit.setPlaceholderText("أي ملاحظات إضافية عن المريض...")
        self.notes_edit.setMaximumHeight(90)
        grid.addWidget(self.notes_edit, 7, 0, 1, 2)

        layout.addLayout(grid)

        # أزرار
        btn_layout = QHBoxLayout()
        btn_layout.addStretch()

        btn_cancel = QPushButton("إلغاء")
        btn_cancel.setObjectName("btn_secondary")
        btn_cancel.setFixedHeight(38)
        btn_cancel.setMinimumWidth(100)
        btn_cancel.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_cancel.clicked.connect(self.reject)

        btn_save = QPushButton("💾  حفظ البيانات")
        btn_save.setFixedHeight(38)
        btn_save.setMinimumWidth(140)
        btn_save.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_save.clicked.connect(self._on_save)

        btn_layout.addWidget(btn_cancel)
        btn_layout.addSpacing(8)
        btn_layout.addWidget(btn_save)
        layout.addLayout(btn_layout)

    def _lbl(self, text: str) -> QLabel:
        lbl = QLabel(text)
        lbl.setObjectName("label_field")
        return lbl

    def _fill_data(self):
        if not self.patient_data:
            return
        self.name_edit.setText(self.patient_data.get("full_name", ""))
        self.phone_edit.setText(self.patient_data.get("phone", ""))
        self.address_edit.setText(self.patient_data.get("address", ""))
        self.notes_edit.setPlainText(self.patient_data.get("notes", ""))

        gender = self.patient_data.get("gender", "")
        idx = self.gender_combo.findText(gender)
        if idx >= 0:
            self.gender_combo.setCurrentIndex(idx)

        bd = self.patient_data.get("birth_date", "")
        if bd:
            try:
                parts = bd.split("-")
                self.birth_date.setDate(QDate(int(parts[0]), int(parts[1]), int(parts[2])))
            except Exception:
                pass

    def _on_save(self):
        if not self.name_edit.text().strip():
            self.name_edit.setStyleSheet("border-color: #DC2626;")
            self.name_edit.setPlaceholderText("⚠️ هذا الحقل مطلوب")
            return
        self.accept()

    def get_data(self) -> dict:
        return {
            "full_name": self.name_edit.text().strip(),
            "phone": self.phone_edit.text().strip(),
            "gender": self.gender_combo.currentText(),
            "birth_date": self.birth_date.date().toString("yyyy-MM-dd"),
            "address": self.address_edit.text().strip(),
            "notes": self.notes_edit.toPlainText().strip(),
        }
