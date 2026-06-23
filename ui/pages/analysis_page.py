"""
صفحة تحليل الوجه
"""

import os, json
import cv2
import numpy as np
from pathlib import Path

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QComboBox, QFrame, QGroupBox, QGridLayout, QProgressBar,
    QFileDialog, QSplitter, QScrollArea, QSizePolicy, QTableWidget,
    QTableWidgetItem, QHeaderView, QTextEdit
)
from PyQt6.QtCore import Qt, QThread, pyqtSignal, QSize
from PyQt6.QtGui import QPixmap, QImage, QColor

from database.db_manager import DatabaseManager
from utils.app_config import AppConfig
from core.face_analyzer import FaceAnalyzer


class AnalysisWorker(QThread):
    finished = pyqtSignal(object, object, object)  # landmarks, measurements, annotated_img
    error = pyqtSignal(str)

    def __init__(self, image_path: str):
        super().__init__()
        self.image_path = image_path
        self._analyzer = FaceAnalyzer()

    def run(self):
        try:
            lm, meas, annotated = self._analyzer.analyze(self.image_path)
            self.finished.emit(lm, meas, annotated)
        except Exception as e:
            self.error.emit(str(e))


def numpy_to_pixmap(img: np.ndarray) -> QPixmap:
    """تحويل صورة NumPy إلى QPixmap."""
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    h, w, ch = img_rgb.shape
    qimg = QImage(img_rgb.data, w, h, ch * w, QImage.Format.Format_RGB888)
    return QPixmap.fromImage(qimg)


class ImageLabel(QLabel):
    """QLabel قابلة لعرض الصور مع تكبير تلقائي."""
    def __init__(self):
        super().__init__()
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setMinimumSize(300, 300)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        self.setStyleSheet("background: #1A1A1A; border-radius: 10px; color: #555;")
        self.setText("لم يتم تحميل صورة بعد\nاضغط 'تحميل صورة' للبدء")
        self._pixmap = None

    def set_pixmap(self, pix: QPixmap):
        self._pixmap = pix
        self._update()

    def resizeEvent(self, e):
        self._update()
        super().resizeEvent(e)

    def _update(self):
        if self._pixmap:
            scaled = self._pixmap.scaled(
                self.size(), Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )
            super().setPixmap(scaled)


class AnalysisPage(QWidget):
    def __init__(self, db: DatabaseManager, config: AppConfig):
        super().__init__()
        self.db = db
        self.config = config
        self._current_image_path = None
        self._current_landmarks = None
        self._current_measurements = None
        self._current_session_id = None
        self._worker = None
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 20, 28, 20)
        layout.setSpacing(16)

        # شريط الأدوات العلوي
        toolbar = QHBoxLayout()

        # اختيار المريض
        toolbar.addWidget(QLabel("المريض:"))
        self.patient_combo = QComboBox()
        self.patient_combo.setMinimumWidth(220)
        self.patient_combo.setMinimumHeight(36)
        self.patient_combo.currentIndexChanged.connect(self._on_patient_changed)
        toolbar.addWidget(self.patient_combo)

        toolbar.addSpacing(12)

        # اختيار الجلسة
        toolbar.addWidget(QLabel("الجلسة:"))
        self.session_combo = QComboBox()
        self.session_combo.setMinimumWidth(200)
        self.session_combo.setMinimumHeight(36)
        toolbar.addWidget(self.session_combo)

        toolbar.addStretch()

        btn_load = QPushButton("📂  تحميل صورة")
        btn_load.setFixedHeight(38)
        btn_load.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_load.clicked.connect(self._load_image)
        toolbar.addWidget(btn_load)

        btn_analyze = QPushButton("🔬  تحليل الوجه")
        btn_analyze.setFixedHeight(38)
        btn_analyze.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_analyze.clicked.connect(self._start_analysis)
        self.btn_analyze = btn_analyze
        toolbar.addWidget(btn_analyze)

        btn_save = QPushButton("💾  حفظ التحليل")
        btn_save.setFixedHeight(38)
        btn_save.setObjectName("btn_secondary")
        btn_save.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_save.clicked.connect(self._save_analysis)
        self.btn_save = btn_save
        toolbar.addWidget(btn_save)

        layout.addLayout(toolbar)

        # شريط التقدم
        self.progress = QProgressBar()
        self.progress.setVisible(False)
        self.progress.setRange(0, 0)
        self.progress.setFixedHeight(6)
        layout.addWidget(self.progress)

        # المحتوى الرئيسي - Splitter
        splitter = QSplitter(Qt.Orientation.Horizontal)

        # ── الصور (يسار) ──
        images_widget = QWidget()
        images_layout = QVBoxLayout(images_widget)
        images_layout.setContentsMargins(0, 0, 8, 0)
        images_layout.setSpacing(8)

        img_tabs_layout = QHBoxLayout()
        self.btn_original = QPushButton("الصورة الأصلية")
        self.btn_original.setCheckable(True)
        self.btn_original.setChecked(True)
        self.btn_original.setObjectName("btn_secondary")
        self.btn_original.clicked.connect(lambda: self._show_image_tab("original"))
        self.btn_annotated = QPushButton("الصورة المحللة")
        self.btn_annotated.setCheckable(True)
        self.btn_annotated.setObjectName("btn_secondary")
        self.btn_annotated.clicked.connect(lambda: self._show_image_tab("annotated"))
        img_tabs_layout.addWidget(self.btn_original)
        img_tabs_layout.addWidget(self.btn_annotated)
        img_tabs_layout.addStretch()
        images_layout.addLayout(img_tabs_layout)

        self.image_label = ImageLabel()
        images_layout.addWidget(self.image_label)

        splitter.addWidget(images_widget)

        # ── النتائج (يمين) ──
        results_widget = QWidget()
        results_layout = QVBoxLayout(results_widget)
        results_layout.setContentsMargins(8, 0, 0, 0)
        results_layout.setSpacing(12)

        # القياسات
        meas_group = QGroupBox("📐  القياسات التشريحية")
        meas_layout = QVBoxLayout(meas_group)
        self.meas_table = QTableWidget(0, 2)
        self.meas_table.setHorizontalHeaderLabels(["القيمة", "القياس"])
        self.meas_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        self.meas_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        self.meas_table.verticalHeader().setVisible(False)
        self.meas_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.meas_table.setAlternatingRowColors(True)
        self.meas_table.setStyleSheet("QTableWidget { alternate-background-color: #F8FAF9; }")
        self.meas_table.setMinimumHeight(240)
        meas_layout.addWidget(self.meas_table)
        results_layout.addWidget(meas_group)

        # ملاحظات
        notes_group = QGroupBox("📝  ملاحظات التحليل")
        notes_layout = QVBoxLayout(notes_group)
        self.notes_edit = QTextEdit()
        self.notes_edit.setPlaceholderText("أدخل ملاحظاتك التشريحية هنا...")
        self.notes_edit.setMaximumHeight(120)
        notes_layout.addWidget(self.notes_edit)
        results_layout.addWidget(notes_group)

        splitter.addWidget(results_widget)
        splitter.setSizes([600, 400])

        layout.addWidget(splitter)

        # رسالة الحالة
        self.status_label = QLabel("جاهز. حمّل صورة للبدء في التحليل.")
        self.status_label.setObjectName("label_muted")
        layout.addWidget(self.status_label)

        # حالة الصور
        self._original_pixmap = None
        self._annotated_pixmap = None

        self.refresh()

    def refresh(self):
        """إعادة تحميل قائمة المرضى."""
        patients = self.db.search_patients()
        self.patient_combo.blockSignals(True)
        self.patient_combo.clear()
        self.patient_combo.addItem("-- اختر مريضاً --", None)
        for p in patients:
            self.patient_combo.addItem(p["full_name"], p["id"])
        self.patient_combo.blockSignals(False)

    def _on_patient_changed(self):
        patient_id = self.patient_combo.currentData()
        self.session_combo.clear()
        if not patient_id:
            return
        sessions = self.db.get_patient_sessions(patient_id)
        self.session_combo.addItem("-- اختر جلسة --", None)
        for s in sessions:
            label = f"جلسة {s['id']} — {(s['session_date'] or '')[:10]}"
            self.session_combo.addItem(label, s["id"])

    def _load_image(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "اختر صورة الوجه", "",
            "صور (*.jpg *.jpeg *.png *.bmp *.webp)"
        )
        if not path:
            return
        self._current_image_path = path
        pix = QPixmap(path)
        if pix.isNull():
            self.status_label.setText("⚠️ تعذّر تحميل الصورة")
            return
        self._original_pixmap = pix
        self._annotated_pixmap = None
        self._show_image_tab("original")
        self.status_label.setText(f"✅ تم تحميل الصورة: {Path(path).name}")

    def _show_image_tab(self, tab: str):
        self.btn_original.setChecked(tab == "original")
        self.btn_annotated.setChecked(tab == "annotated")
        if tab == "original" and self._original_pixmap:
            self.image_label.set_pixmap(self._original_pixmap)
        elif tab == "annotated" and self._annotated_pixmap:
            self.image_label.set_pixmap(self._annotated_pixmap)

    def _start_analysis(self):
        if not self._current_image_path:
            self.status_label.setText("⚠️ يرجى تحميل صورة أولاً")
            return

        self.progress.setVisible(True)
        self.btn_analyze.setEnabled(False)
        self.status_label.setText("⏳ جاري التحليل...")

        self._worker = AnalysisWorker(self._current_image_path)
        self._worker.finished.connect(self._on_analysis_done)
        self._worker.error.connect(self._on_analysis_error)
        self._worker.start()

    def _on_analysis_done(self, landmarks, measurements, annotated_img):
        self.progress.setVisible(False)
        self.btn_analyze.setEnabled(True)

        self._current_landmarks = landmarks
        self._current_measurements = measurements

        if annotated_img is not None:
            self._annotated_pixmap = numpy_to_pixmap(annotated_img)
            self._show_image_tab("annotated")

        if measurements:
            report = measurements.to_arabic_report()
            self.meas_table.setRowCount(0)
            for name, value in report.items():
                row = self.meas_table.rowCount()
                self.meas_table.insertRow(row)
                name_item = QTableWidgetItem(name)
                val_item = QTableWidgetItem(value)
                val_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.meas_table.setItem(row, 1, name_item)
                self.meas_table.setItem(row, 0, val_item)
            self.status_label.setText("✅ اكتمل التحليل بنجاح! يمكنك الآن حفظ النتائج أو الانتقال إلى المحاكاة.")
        else:
            self.status_label.setText("⚠️ لم يُكتشف وجه في الصورة. حاول صورة أوضح.")

    def _on_analysis_error(self, msg: str):
        self.progress.setVisible(False)
        self.btn_analyze.setEnabled(True)
        self.status_label.setText(f"❌ خطأ في التحليل: {msg}")

    def _save_analysis(self):
        if not self._current_landmarks or not self._current_measurements:
            self.status_label.setText("⚠️ لا توجد نتائج تحليل لحفظها")
            return
        session_id = self.session_combo.currentData()
        if not session_id:
            self.status_label.setText("⚠️ يرجى اختيار مريض وجلسة أولاً")
            return

        data = {
            "session_id": session_id,
            "image_id": None,
            "landmarks_json": self._current_landmarks.to_json(),
            "measurements": self._current_measurements.to_json(),
            "smile_line": self.notes_edit.toPlainText(),
            "midline_offset": self._current_measurements.midline_deviation,
        }
        self.db.save_analysis(data)
        self.status_label.setText("✅ تم حفظ نتائج التحليل بنجاح.")
