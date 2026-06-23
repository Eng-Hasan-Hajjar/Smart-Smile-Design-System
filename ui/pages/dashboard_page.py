"""
صفحة لوحة التحكم الرئيسية
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QFrame, QGridLayout, QTableWidget, QTableWidgetItem,
    QHeaderView, QSizePolicy
)
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QColor, QFont

from database.db_manager import DatabaseManager
from utils.app_config import AppConfig


class StatCard(QFrame):
    def __init__(self, icon: str, value: str, label: str, color: str = "#0F6E56"):
        super().__init__()
        self.setObjectName("stat_card")
        self.setMinimumHeight(120)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 16, 20, 16)
        layout.setSpacing(6)

        top = QHBoxLayout()
        icon_lbl = QLabel(icon)
        icon_lbl.setObjectName("stat_icon")
        icon_lbl.setStyleSheet(f"font-size: 30px; background: transparent;")
        top.addWidget(icon_lbl)
        top.addStretch()
        layout.addLayout(top)

        val_lbl = QLabel(value)
        val_lbl.setObjectName("stat_value")
        val_lbl.setStyleSheet(f"font-size: 32px; font-weight: bold; color: {color}; background: transparent;")
        self.val_lbl = val_lbl
        layout.addWidget(val_lbl)

        lbl = QLabel(label)
        lbl.setObjectName("stat_label")
        layout.addWidget(lbl)

    def set_value(self, v: str):
        self.val_lbl.setText(v)


class DashboardPage(QWidget):
    def __init__(self, db: DatabaseManager, config: AppConfig):
        super().__init__()
        self.db = db
        self.config = config
        self._build_ui()
        self.refresh()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 24, 28, 24)
        layout.setSpacing(24)

        # ترحيب
        welcome = QLabel(f"أهلاً وسهلاً 👋")
        welcome.setStyleSheet("font-size: 22px; font-weight: bold; color: #0F6E56; background: transparent;")
        layout.addWidget(welcome)

        sub = QLabel(f"إليك ملخص سريع لنشاط العيادة اليوم")
        sub.setStyleSheet("font-size: 13px; color: #6B7280; background: transparent; margin-top: -14px;")
        layout.addWidget(sub)

        # بطاقات الإحصاء
        stats_grid = QGridLayout()
        stats_grid.setSpacing(16)

        self.card_patients = StatCard("👥", "0", "إجمالي المرضى")
        self.card_sessions = StatCard("📋", "0", "إجمالي الجلسات", "#185FA5")
        self.card_completed = StatCard("✅", "0", "جلسات مكتملة", "#15803D")
        self.card_sims = StatCard("✨", "0", "محاكاة منفّذة", "#854F0B")

        stats_grid.addWidget(self.card_patients, 0, 0)
        stats_grid.addWidget(self.card_sessions, 0, 1)
        stats_grid.addWidget(self.card_completed, 0, 2)
        stats_grid.addWidget(self.card_sims, 0, 3)
        layout.addLayout(stats_grid)

        # آخر المرضى
        recent_frame = QFrame()
        recent_frame.setObjectName("card_frame")
        recent_layout = QVBoxLayout(recent_frame)
        recent_layout.setContentsMargins(20, 16, 20, 16)
        recent_layout.setSpacing(12)

        title_row = QHBoxLayout()
        title = QLabel("🕐  آخر المرضى المسجّلين")
        title.setStyleSheet("font-size: 15px; font-weight: bold; color: #0F6E56; background: transparent;")
        title_row.addWidget(title)
        title_row.addStretch()
        recent_layout.addLayout(title_row)

        self.recent_table = QTableWidget(0, 4)
        self.recent_table.setHorizontalHeaderLabels(["التاريخ", "الجنس", "رقم الهاتف", "اسم المريض"])
        self.recent_table.horizontalHeader().setSectionResizeMode(3, QHeaderView.ResizeMode.Stretch)
        self.recent_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        self.recent_table.verticalHeader().setVisible(False)
        self.recent_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.recent_table.setAlternatingRowColors(True)
        self.recent_table.setStyleSheet("QTableWidget { alternate-background-color: #F8FAF9; }")
        self.recent_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.recent_table.setMinimumHeight(220)

        recent_layout.addWidget(self.recent_table)
        layout.addWidget(recent_frame)
        layout.addStretch()

    def refresh(self):
        stats = self.db.get_dashboard_stats()
        self.card_patients.set_value(str(stats["total_patients"]))
        self.card_sessions.set_value(str(stats["total_sessions"]))
        self.card_completed.set_value(str(stats["completed_sessions"]))
        self.card_sims.set_value(str(stats["total_simulations"]))

        self.recent_table.setRowCount(0)
        for row_data in stats["recent_patients"]:
            row = self.recent_table.rowCount()
            self.recent_table.insertRow(row)
            items = [
                row_data["full_name"] or "",
                row_data["phone"] or "",
                row_data["gender"] or "",
                (row_data["created_at"] or "")[:10],
            ]
            for col, text in enumerate(items):
                item = QTableWidgetItem(text)
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.recent_table.setItem(row, 3 - col, item)
