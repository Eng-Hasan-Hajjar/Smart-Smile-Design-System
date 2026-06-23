"""
صفحة الجلسات
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QTableWidget, QTableWidgetItem, QHeaderView, QComboBox,
    QFrame, QDialog, QFormLayout, QTextEdit, QLineEdit,
    QMessageBox, QGroupBox
)
from PyQt6.QtCore import Qt
from database.db_manager import DatabaseManager
from utils.app_config import AppConfig


class SessionDialog(QDialog):
    def __init__(self, parent=None, patients=None):
        super().__init__(parent)
        self.setWindowTitle("جلسة جديدة")
        self.setMinimumWidth(480)
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 20, 24, 20)
        layout.setSpacing(12)

        title = QLabel("➕  إضافة جلسة جديدة")
        title.setObjectName("dialog_title")
        layout.addWidget(title)

        form = QGroupBox()
        form_layout = QFormLayout(form)
        form_layout.setSpacing(10)

        self.patient_combo = QComboBox()
        self.patient_combo.setMinimumHeight(36)
        patients = patients or []
        for p in patients:
            self.patient_combo.addItem(p["full_name"], p["id"])
        form_layout.addRow("المريض:", self.patient_combo)

        self.complaint = QLineEdit()
        self.complaint.setPlaceholderText("السبب الرئيسي للزيارة")
        self.complaint.setMinimumHeight(36)
        form_layout.addRow("الشكوى:", self.complaint)

        self.diagnosis = QTextEdit()
        self.diagnosis.setPlaceholderText("التشخيص...")
        self.diagnosis.setMaximumHeight(80)
        form_layout.addRow("التشخيص:", self.diagnosis)

        self.plan = QTextEdit()
        self.plan.setPlaceholderText("خطة العلاج المقترحة...")
        self.plan.setMaximumHeight(80)
        form_layout.addRow("خطة العلاج:", self.plan)

        self.notes = QTextEdit()
        self.notes.setPlaceholderText("ملاحظات إضافية...")
        self.notes.setMaximumHeight(60)
        form_layout.addRow("ملاحظات:", self.notes)

        layout.addWidget(form)

        btn_row = QHBoxLayout()
        btn_row.addStretch()
        btn_cancel = QPushButton("إلغاء")
        btn_cancel.setObjectName("btn_secondary")
        btn_cancel.setFixedHeight(36)
        btn_cancel.clicked.connect(self.reject)
        btn_save = QPushButton("💾  حفظ الجلسة")
        btn_save.setFixedHeight(36)
        btn_save.clicked.connect(self.accept)
        btn_row.addWidget(btn_cancel)
        btn_row.addSpacing(8)
        btn_row.addWidget(btn_save)
        layout.addLayout(btn_row)

    def get_data(self) -> dict:
        return {
            "patient_id": self.patient_combo.currentData(),
            "chief_complaint": self.complaint.text().strip(),
            "diagnosis": self.diagnosis.toPlainText().strip(),
            "treatment_plan": self.plan.toPlainText().strip(),
            "notes": self.notes.toPlainText().strip(),
        }


class SessionsPage(QWidget):
    def __init__(self, db: DatabaseManager, config: AppConfig):
        super().__init__()
        self.db = db
        self.config = config
        self._build_ui()
        self.refresh()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 24, 28, 24)
        layout.setSpacing(16)

        toolbar = QHBoxLayout()
        self.filter_combo = QComboBox()
        self.filter_combo.addItems(["جميع الجلسات", "جارية", "مكتملة", "مؤجلة"])
        self.filter_combo.setMinimumHeight(36)
        self.filter_combo.currentTextChanged.connect(self.refresh)
        toolbar.addWidget(self.filter_combo)
        toolbar.addStretch()

        self.count_label = QLabel("0 جلسة")
        self.count_label.setStyleSheet("background: #E1F5EE; color: #0F6E56; font-weight: bold; padding: 6px 14px; border-radius: 8px;")
        toolbar.addWidget(self.count_label)

        btn_add = QPushButton("➕  جلسة جديدة")
        btn_add.setFixedHeight(40)
        btn_add.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_add.clicked.connect(self._add_session)
        toolbar.addWidget(btn_add)
        layout.addLayout(toolbar)

        self.table = QTableWidget(0, 6)
        self.table.setHorizontalHeaderLabels(["الإجراءات", "الحالة", "خطة العلاج", "الشكوى", "تاريخ الجلسة", "المريض"])
        self.table.horizontalHeader().setSectionResizeMode(5, QHeaderView.ResizeMode.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(3, QHeaderView.ResizeMode.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Fixed)
        self.table.setColumnWidth(0, 120)
        self.table.verticalHeader().setVisible(False)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setAlternatingRowColors(True)
        layout.addWidget(self.table)

    def refresh(self):
        sessions = self.db.get_connection().execute("""
            SELECT s.*, p.full_name
            FROM sessions s
            JOIN patients p ON s.patient_id = p.id
            ORDER BY s.session_date DESC
        """).fetchall()

        f = self.filter_combo.currentText()
        if f != "جميع الجلسات":
            sessions = [s for s in sessions if s["status"] == f]

        self.table.setRowCount(0)
        self.count_label.setText(f"{len(sessions)} جلسة")

        STATUS_COLORS = {
            "جارية": "#DBEAFE",
            "مكتملة": "#DCFCE7",
            "مؤجلة": "#FEF3C7",
            "ملغاة": "#FEE2E2",
        }

        for s in sessions:
            row = self.table.rowCount()
            self.table.insertRow(row)
            self.table.setRowHeight(row, 50)

            actions = QWidget()
            a_layout = QHBoxLayout(actions)
            a_layout.setContentsMargins(4, 2, 4, 2)
            a_layout.setSpacing(4)
            btn_done = QPushButton("✅")
            btn_done.setObjectName("btn_icon")
            btn_done.setFixedSize(30, 30)
            btn_done.setToolTip("تعيين كمكتملة")
            btn_done.clicked.connect(lambda _, sid=s["id"]: self._mark_done(sid))
            a_layout.addWidget(btn_done)
            a_layout.addStretch()
            self.table.setCellWidget(row, 0, actions)

            status = s["status"] or "جارية"
            cols = [
                s["full_name"] or "",
                (s["session_date"] or "")[:16],
                s["chief_complaint"] or "",
                s["treatment_plan"] or "",
                status,
            ]
            for ci, text in enumerate(cols):
                item = QTableWidgetItem(text)
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                if ci == 4 and status in STATUS_COLORS:
                    item.setBackground(QTableWidgetItem().background())
                    from PyQt6.QtGui import QColor
                    item.setForeground(QColor("#0F6E56"))
                self.table.setItem(row, 5 - ci, item)

    def _add_session(self):
        patients = self.db.search_patients()
        dlg = SessionDialog(self, patients)
        if dlg.exec():
            data = dlg.get_data()
            if data["patient_id"]:
                self.db.add_session(data)
                self.refresh()

    def _mark_done(self, session_id: int):
        self.db.update_session_status(session_id, "مكتملة")
        self.refresh()
