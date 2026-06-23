"""
صفحة إدارة المرضى
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QTableWidget, QTableWidgetItem, QHeaderView, QLineEdit,
    QFrame, QMessageBox, QSizePolicy, QAbstractItemView
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QColor

from database.db_manager import DatabaseManager
from utils.app_config import AppConfig
from ui.dialogs.patient_dialog import PatientDialog


class PatientsPage(QWidget):
    patient_selected = pyqtSignal(int)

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

        # شريط الأدوات
        toolbar = QHBoxLayout()

        # بحث
        self.search_box = QLineEdit()
        self.search_box.setObjectName("search_box")
        self.search_box.setPlaceholderText("🔍  البحث باسم المريض أو رقم الهاتف...")
        self.search_box.setFixedHeight(40)
        self.search_box.textChanged.connect(self._on_search)
        toolbar.addWidget(self.search_box)

        toolbar.addStretch()

        count_lbl_frame = QFrame()
        count_lbl_frame.setStyleSheet("background: #E1F5EE; border-radius: 8px; padding: 0;")
        count_layout = QHBoxLayout(count_lbl_frame)
        count_layout.setContentsMargins(12, 6, 12, 6)
        self.count_label = QLabel("0 مريض")
        self.count_label.setStyleSheet("color: #0F6E56; font-weight: bold; font-size: 13px; background: transparent;")
        count_layout.addWidget(self.count_label)
        toolbar.addWidget(count_lbl_frame)

        toolbar.addSpacing(12)

        btn_add = QPushButton("➕  إضافة مريض جديد")
        btn_add.setFixedHeight(40)
        btn_add.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_add.clicked.connect(self._add_patient)
        toolbar.addWidget(btn_add)

        layout.addLayout(toolbar)

        # الجدول الرئيسي
        self.table = QTableWidget(0, 7)
        self.table.setHorizontalHeaderLabels([
            "الإجراءات", "تاريخ التسجيل", "العنوان", "الجنس", "تاريخ الميلاد", "رقم الهاتف", "اسم المريض"
        ])
        hdr = self.table.horizontalHeader()
        hdr.setSectionResizeMode(6, QHeaderView.ResizeMode.Stretch)
        hdr.setSectionResizeMode(5, QHeaderView.ResizeMode.ResizeToContents)
        hdr.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)
        hdr.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
        hdr.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        hdr.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
        hdr.setSectionResizeMode(0, QHeaderView.ResizeMode.Fixed)
        self.table.setColumnWidth(0, 140)

        self.table.verticalHeader().setVisible(False)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setAlternatingRowColors(True)
        self.table.setStyleSheet("QTableWidget { alternate-background-color: #F8FAF9; }")
        self.table.setMinimumHeight(400)
        self.table.doubleClicked.connect(self._open_patient)

        layout.addWidget(self.table)

    def refresh(self):
        self._load_patients(self.search_box.text())

    def _load_patients(self, query: str = ""):
        patients = self.db.search_patients(query)
        self.table.setRowCount(0)
        self.count_label.setText(f"{len(patients)} مريض")

        for p in patients:
            row = self.table.rowCount()
            self.table.insertRow(row)

            # أزرار الإجراءات
            actions_widget = QWidget()
            actions_layout = QHBoxLayout(actions_widget)
            actions_layout.setContentsMargins(6, 2, 6, 2)
            actions_layout.setSpacing(4)

            btn_view = QPushButton("👁")
            btn_view.setObjectName("btn_icon")
            btn_view.setFixedSize(30, 30)
            btn_view.setToolTip("عرض التفاصيل")
            btn_view.setCursor(Qt.CursorShape.PointingHandCursor)
            btn_view.clicked.connect(lambda _, pid=p["id"]: self._view_patient(pid))

            btn_edit = QPushButton("✏️")
            btn_edit.setObjectName("btn_icon")
            btn_edit.setFixedSize(30, 30)
            btn_edit.setToolTip("تعديل")
            btn_edit.setCursor(Qt.CursorShape.PointingHandCursor)
            btn_edit.clicked.connect(lambda _, pid=p["id"]: self._edit_patient(pid))

            btn_del = QPushButton("🗑")
            btn_del.setObjectName("btn_icon")
            btn_del.setFixedSize(30, 30)
            btn_del.setToolTip("حذف")
            btn_del.setCursor(Qt.CursorShape.PointingHandCursor)
            btn_del.setStyleSheet("QPushButton#btn_icon:hover { background-color: #FEE2E2; color: #DC2626; }")
            btn_del.clicked.connect(lambda _, pid=p["id"], name=p["full_name"]: self._delete_patient(pid, name))

            actions_layout.addWidget(btn_view)
            actions_layout.addWidget(btn_edit)
            actions_layout.addWidget(btn_del)
            actions_layout.addStretch()

            self.table.setCellWidget(row, 0, actions_widget)
            self.table.setRowHeight(row, 50)

            data = [
                p["full_name"] or "",
                p["phone"] or "",
                p["birth_date"] or "",
                p["gender"] or "",
                p["address"] or "",
                (p["created_at"] or "")[:10],
            ]
            for col_offset, text in enumerate(data):
                item = QTableWidgetItem(text)
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                item.setData(Qt.ItemDataRole.UserRole, p["id"])
                self.table.setItem(row, 6 - col_offset, item)

    def _on_search(self, text: str):
        self._load_patients(text)

    def _add_patient(self):
        dlg = PatientDialog(self)
        if dlg.exec():
            data = dlg.get_data()
            self.db.add_patient(data)
            self.refresh()

    def _edit_patient(self, patient_id: int):
        p = self.db.get_patient(patient_id)
        if not p:
            return
        dlg = PatientDialog(self, dict(p))
        if dlg.exec():
            data = dlg.get_data()
            self.db.update_patient(patient_id, data)
            self.refresh()

    def _view_patient(self, patient_id: int):
        self.patient_selected.emit(patient_id)

    def _delete_patient(self, patient_id: int, name: str):
        reply = QMessageBox.question(
            self, "تأكيد الحذف",
            f"هل أنت متأكد من حذف المريض:\n{name}\nسيتم حذف جميع سجلاته وصوره.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            self.db.delete_patient(patient_id)
            self.refresh()

    def _open_patient(self):
        row = self.table.currentRow()
        item = self.table.item(row, 6)
        if item:
            pid = item.data(Qt.ItemDataRole.UserRole)
            if pid:
                self._view_patient(pid)

    def set_patient(self, patient_id: int):
        pass
