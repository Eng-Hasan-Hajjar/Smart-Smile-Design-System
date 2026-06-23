"""
صفحة التقارير
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QTableWidget, QTableWidgetItem, QHeaderView, QComboBox,
    QFileDialog, QFrame, QGroupBox, QTextEdit, QMessageBox
)
from PyQt6.QtCore import Qt
from database.db_manager import DatabaseManager
from utils.app_config import AppConfig
from pathlib import Path


class ReportsPage(QWidget):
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
        toolbar.addWidget(QLabel("المريض:"))
        self.patient_combo = QComboBox()
        self.patient_combo.setMinimumWidth(220)
        self.patient_combo.setMinimumHeight(36)
        self.patient_combo.currentIndexChanged.connect(self._load_sessions)
        toolbar.addWidget(self.patient_combo)
        toolbar.addSpacing(12)
        toolbar.addWidget(QLabel("الجلسة:"))
        self.session_combo = QComboBox()
        self.session_combo.setMinimumWidth(200)
        self.session_combo.setMinimumHeight(36)
        toolbar.addWidget(self.session_combo)
        toolbar.addStretch()

        btn_generate = QPushButton("📄  إنشاء تقرير PDF")
        btn_generate.setFixedHeight(40)
        btn_generate.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_generate.clicked.connect(self._generate_report)
        toolbar.addWidget(btn_generate)
        layout.addLayout(toolbar)

        # معاينة
        preview_group = QGroupBox("معاينة التقرير")
        preview_layout = QVBoxLayout(preview_group)
        self.preview_text = QTextEdit()
        self.preview_text.setReadOnly(True)
        self.preview_text.setPlaceholderText("اختر مريضاً وجلسة لمعاينة التقرير...")
        self.preview_text.setStyleSheet("font-family: 'Cairo', Arial; font-size: 13px; line-height: 1.8;")
        preview_layout.addWidget(self.preview_text)
        layout.addWidget(preview_group)

        self.status_label = QLabel("")
        self.status_label.setObjectName("label_muted")
        layout.addWidget(self.status_label)

    def refresh(self):
        patients = self.db.search_patients()
        self.patient_combo.blockSignals(True)
        self.patient_combo.clear()
        self.patient_combo.addItem("-- اختر مريضاً --", None)
        for p in patients:
            self.patient_combo.addItem(p["full_name"], p["id"])
        self.patient_combo.blockSignals(False)

    def _load_sessions(self):
        pid = self.patient_combo.currentData()
        self.session_combo.clear()
        if not pid:
            return
        sessions = self.db.get_patient_sessions(pid)
        self.session_combo.addItem("-- اختر جلسة --", None)
        for s in sessions:
            self.session_combo.addItem(f"جلسة {s['id']} — {(s['session_date'] or '')[:10]}", s["id"])
        self._build_preview(pid)

    def _build_preview(self, patient_id: int):
        p = self.db.get_patient(patient_id)
        if not p:
            return
        clinic = self.config.clinic_name
        doctor = self.config.doctor_name
        sessions = self.db.get_patient_sessions(patient_id)
        sims = self.db.get_connection().execute(
            "SELECT COUNT(*) FROM simulations WHERE session_id IN (SELECT id FROM sessions WHERE patient_id=?)",
            (patient_id,)
        ).fetchone()[0]

        lines = [
            f"{'='*50}",
            f"  {clinic}",
            f"{'='*50}",
            f"",
            f"📋  بيانات المريض:",
            f"  الاسم: {p['full_name']}",
            f"  الهاتف: {p['phone'] or 'غير محدد'}",
            f"  الجنس: {p['gender'] or 'غير محدد'}",
            f"  تاريخ الميلاد: {p['birth_date'] or 'غير محدد'}",
            f"  العنوان: {p['address'] or 'غير محدد'}",
            f"",
            f"📊  ملخص العلاج:",
            f"  عدد الجلسات: {len(sessions)}",
            f"  عدد المحاكاة المنفّذة: {sims}",
            f"",
        ]
        for i, s in enumerate(sessions, 1):
            lines += [
                f"─── الجلسة {i} ({(s['session_date'] or '')[:10]}) ───",
                f"  الحالة: {s['status']}",
                f"  الشكوى: {s['chief_complaint'] or '—'}",
                f"  التشخيص: {s['diagnosis'] or '—'}",
                f"  خطة العلاج: {s['treatment_plan'] or '—'}",
                f"  ملاحظات: {s['notes'] or '—'}",
                f"",
            ]
        lines += [
            f"{'='*50}",
            f"  الطبيب المعالج: {doctor}",
            f"  مطوّر بواسطة: شركة عقل رقمي",
            f"{'='*50}",
        ]
        self.preview_text.setPlainText("\n".join(lines))

    def _generate_report(self):
        pid = self.patient_combo.currentData()
        if not pid:
            self.status_label.setText("⚠️ اختر مريضاً أولاً")
            return

        path, _ = QFileDialog.getSaveFileName(
            self, "حفظ التقرير", f"تقرير_مريض_{pid}.pdf", "PDF (*.pdf)"
        )
        if not path:
            return

        try:
            self._export_pdf(path, pid)
            self.status_label.setText(f"✅ تم إنشاء التقرير: {Path(path).name}")
        except Exception as e:
            self.status_label.setText(f"❌ خطأ: {e}")

    def _export_pdf(self, path: str, patient_id: int):
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
        from reportlab.lib import colors
        from reportlab.lib.units import cm
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont

        p = self.db.get_patient(patient_id)
        sessions = self.db.get_patient_sessions(patient_id)

        doc = SimpleDocTemplate(path, pagesize=A4, rightMargin=2*cm, leftMargin=2*cm,
                                topMargin=2*cm, bottomMargin=2*cm)

        styles = getSampleStyleSheet()
        elements = []

        # العنوان
        title_style = ParagraphStyle("title", fontSize=16, alignment=1,
                                     textColor=colors.HexColor("#0F6E56"), spaceAfter=8)
        elements.append(Paragraph(self.config.clinic_name, title_style))

        sub_style = ParagraphStyle("sub", fontSize=11, alignment=1,
                                   textColor=colors.gray, spaceAfter=20)
        elements.append(Paragraph("تقرير المريض — نظام تصميم الابتسامة الذكي", sub_style))

        body = ParagraphStyle("body", fontSize=10, spaceAfter=6, leading=16)

        # بيانات المريض
        data = [
            ["الاسم", p["full_name"] or ""],
            ["الهاتف", p["phone"] or ""],
            ["الجنس", p["gender"] or ""],
            ["تاريخ الميلاد", p["birth_date"] or ""],
            ["العنوان", p["address"] or ""],
        ]
        tbl = Table(data, colWidths=[5*cm, 12*cm])
        tbl.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#E1F5EE")),
            ("TEXTCOLOR", (0, 0), (0, -1), colors.HexColor("#0F6E56")),
            ("FONTSIZE", (0, 0), (-1, -1), 10),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#D1D5DB")),
            ("PADDING", (0, 0), (-1, -1), 8),
            ("ALIGN", (0, 0), (-1, -1), "RIGHT"),
        ]))
        elements.append(tbl)
        elements.append(Spacer(1, 0.5*cm))

        doc.build(elements)
