"""
صفحة محاكاة الابتسامة — الميزة الرئيسية
"""

import cv2
import numpy as np
import json
import os
from pathlib import Path

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QComboBox, QFrame, QGroupBox, QGridLayout, QSlider,
    QFileDialog, QSplitter, QCheckBox, QScrollArea,
    QSizePolicy, QSpinBox
)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QPixmap, QImage, QColor

from database.db_manager import DatabaseManager
from utils.app_config import AppConfig
from core.smile_simulator import SmileSimulator, ToothSettings, TOOTH_COLORS, TOOTH_SHAPES
from ui.pages.analysis_page import ImageLabel, numpy_to_pixmap


class ColorButton(QPushButton):
    """زر لون ملون."""
    def __init__(self, name: str, bgr: tuple):
        super().__init__()
        self.color_name = name
        self.bgr = bgr
        self.setFixedSize(36, 36)
        self.setToolTip(name)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        r, g, b = bgr[2], bgr[1], bgr[0]
        self.setStyleSheet(f"""
            QPushButton {{
                background-color: rgb({r},{g},{b});
                border: 2px solid #D1D5DB;
                border-radius: 18px;
            }}
            QPushButton:checked {{
                border: 3px solid #0F6E56;
            }}
            QPushButton:hover {{
                border: 2px solid #0F6E56;
            }}
        """)
        self.setCheckable(True)


class SimulationPage(QWidget):
    def __init__(self, db: DatabaseManager, config: AppConfig):
        super().__init__()
        self.db = db
        self.config = config
        self._simulator = SmileSimulator()
        self._current_image_path = None
        self._original_image = None
        self._simulated_image = None
        self._settings = ToothSettings()
        self._update_timer = QTimer()
        self._update_timer.setSingleShot(True)
        self._update_timer.timeout.connect(self._run_simulation)
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 20, 28, 20)
        layout.setSpacing(16)

        # شريط الأدوات
        toolbar = QHBoxLayout()

        toolbar.addWidget(QLabel("المريض:"))
        self.patient_combo = QComboBox()
        self.patient_combo.setMinimumWidth(200)
        self.patient_combo.setMinimumHeight(36)
        self.patient_combo.currentIndexChanged.connect(self._on_patient_changed)
        toolbar.addWidget(self.patient_combo)

        toolbar.addSpacing(12)
        toolbar.addWidget(QLabel("الجلسة:"))
        self.session_combo = QComboBox()
        self.session_combo.setMinimumWidth(180)
        self.session_combo.setMinimumHeight(36)
        toolbar.addWidget(self.session_combo)

        toolbar.addStretch()

        btn_load = QPushButton("📂  تحميل صورة")
        btn_load.setFixedHeight(38)
        btn_load.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_load.clicked.connect(self._load_image)
        toolbar.addWidget(btn_load)

        btn_export = QPushButton("💾  حفظ النتيجة")
        btn_export.setFixedHeight(38)
        btn_export.setObjectName("btn_secondary")
        btn_export.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_export.clicked.connect(self._export_result)
        toolbar.addWidget(btn_export)

        btn_before_after = QPushButton("🔄  قبل / بعد")
        btn_before_after.setFixedHeight(38)
        btn_before_after.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_before_after.clicked.connect(self._show_before_after)
        toolbar.addWidget(btn_before_after)

        layout.addLayout(toolbar)

        # المحتوى الرئيسي
        splitter = QSplitter(Qt.Orientation.Horizontal)

        # ── لوحة التحكم (يمين) ──
        controls = self._build_controls()
        splitter.addWidget(controls)

        # ── منطقة الصورة (يسار) ──
        image_widget = QWidget()
        image_layout = QVBoxLayout(image_widget)
        image_layout.setContentsMargins(8, 0, 0, 0)

        self.image_label = ImageLabel()
        self.image_label.setMinimumHeight(450)
        image_layout.addWidget(self.image_label)

        self.status_label = QLabel("حمّل صورة وابدأ المحاكاة")
        self.status_label.setObjectName("label_muted")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        image_layout.addWidget(self.status_label)

        splitter.addWidget(image_widget)
        splitter.setSizes([320, 700])

        layout.addWidget(splitter)
        self.refresh()

    def _build_controls(self) -> QWidget:
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFixedWidth(330)
        scroll.setStyleSheet("QScrollArea { border: none; background: transparent; }")

        container = QWidget()
        container.setStyleSheet("background: transparent;")
        layout = QVBoxLayout(container)
        layout.setContentsMargins(0, 0, 8, 16)
        layout.setSpacing(12)

        # ── شكل الأسنان ──
        shape_group = QGroupBox("🦷  شكل الأسنان")
        shape_layout = QVBoxLayout(shape_group)
        shape_layout.setSpacing(6)

        self.shape_combo = QComboBox()
        self.shape_combo.addItems(TOOTH_SHAPES)
        self.shape_combo.setMinimumHeight(36)
        self.shape_combo.currentTextChanged.connect(self._on_setting_changed)
        shape_layout.addWidget(self.shape_combo)

        # عدد الأسنان
        num_layout = QHBoxLayout()
        num_layout.addWidget(QLabel("عدد الأسنان المرئية:"))
        self.num_spin = QSpinBox()
        self.num_spin.setRange(4, 12)
        self.num_spin.setValue(8)
        self.num_spin.setMinimumHeight(36)
        self.num_spin.valueChanged.connect(self._on_setting_changed)
        num_layout.addWidget(self.num_spin)
        shape_layout.addLayout(num_layout)

        # الأسنان السفلية
        self.lower_check = QCheckBox("إظهار الأسنان السفلية")
        self.lower_check.stateChanged.connect(self._on_setting_changed)
        shape_layout.addWidget(self.lower_check)

        layout.addWidget(shape_group)

        # ── لون الأسنان ──
        color_group = QGroupBox("🎨  لون الأسنان")
        color_layout = QVBoxLayout(color_group)

        colors_row = QHBoxLayout()
        colors_row.setSpacing(8)
        self._color_buttons = []
        for name, bgr in TOOTH_COLORS.items():
            btn = ColorButton(name, bgr)
            btn.clicked.connect(lambda _, b=btn: self._on_color_selected(b))
            colors_row.addWidget(btn)
            self._color_buttons.append(btn)
        self._color_buttons[0].setChecked(True)
        color_layout.addLayout(colors_row)

        self.color_label = QLabel(f"اللون المختار: {list(TOOTH_COLORS.keys())[0]}")
        self.color_label.setObjectName("label_muted")
        color_layout.addWidget(self.color_label)

        # السطوع
        bright_row = QHBoxLayout()
        bright_row.addWidget(QLabel("السطوع:"))
        self.bright_slider = QSlider(Qt.Orientation.Horizontal)
        self.bright_slider.setRange(-50, 50)
        self.bright_slider.setValue(0)
        self.bright_slider.valueChanged.connect(self._on_setting_changed)
        bright_row.addWidget(self.bright_slider)
        self.bright_val = QLabel("0")
        self.bright_val.setFixedWidth(28)
        bright_row.addWidget(self.bright_val)
        color_layout.addLayout(bright_row)

        layout.addWidget(color_group)

        # ── الأبعاد ──
        size_group = QGroupBox("📏  أبعاد الأسنان")
        size_layout = QVBoxLayout(size_group)

        # العرض
        w_row = QHBoxLayout()
        w_row.addWidget(QLabel("العرض:"))
        self.width_slider = QSlider(Qt.Orientation.Horizontal)
        self.width_slider.setRange(60, 140)
        self.width_slider.setValue(100)
        self.width_slider.valueChanged.connect(self._on_setting_changed)
        w_row.addWidget(self.width_slider)
        self.width_val = QLabel("100%")
        self.width_val.setFixedWidth(38)
        w_row.addWidget(self.width_val)
        size_layout.addLayout(w_row)

        # الارتفاع
        h_row = QHBoxLayout()
        h_row.addWidget(QLabel("الارتفاع:"))
        self.height_slider = QSlider(Qt.Orientation.Horizontal)
        self.height_slider.setRange(60, 140)
        self.height_slider.setValue(100)
        self.height_slider.valueChanged.connect(self._on_setting_changed)
        h_row.addWidget(self.height_slider)
        self.height_val = QLabel("100%")
        self.height_val.setFixedWidth(38)
        h_row.addWidget(self.height_val)
        size_layout.addLayout(h_row)

        layout.addWidget(size_group)

        # ── زر إعادة التعيين ──
        btn_reset = QPushButton("🔄  إعادة تعيين الإعدادات")
        btn_reset.setObjectName("btn_secondary")
        btn_reset.setFixedHeight(36)
        btn_reset.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_reset.clicked.connect(self._reset_settings)
        layout.addWidget(btn_reset)

        layout.addStretch()
        scroll.setWidget(container)
        return scroll

    def refresh(self):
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
        img = cv2.imread(path)
        if img is None:
            self.status_label.setText("⚠️ تعذّر فتح الصورة")
            return
        self._current_image_path = path
        self._original_image = img
        self.image_label.set_pixmap(numpy_to_pixmap(img))
        self.status_label.setText("✅ الصورة محمّلة — عدّل الإعدادات لرؤية المحاكاة الفورية")
        self._schedule_simulation()

    def _on_color_selected(self, clicked_btn: ColorButton):
        for btn in self._color_buttons:
            btn.setChecked(False)
        clicked_btn.setChecked(True)
        self._settings.color = clicked_btn.bgr
        self._settings.color_name = clicked_btn.color_name
        self.color_label.setText(f"اللون المختار: {clicked_btn.color_name}")
        self._schedule_simulation()

    def _on_setting_changed(self):
        self.bright_val.setText(str(self.bright_slider.value()))
        self.width_val.setText(f"{self.width_slider.value()}%")
        self.height_val.setText(f"{self.height_slider.value()}%")
        self._schedule_simulation()

    def _schedule_simulation(self):
        """تأخير المحاكاة قليلاً لتجنب الثقل عند تحريك السلايدر."""
        self._update_timer.start(120)

    def _run_simulation(self):
        if self._original_image is None:
            return

        self._settings.shape = self.shape_combo.currentText()
        self._settings.num_upper = self.num_spin.value()
        self._settings.show_lower = self.lower_check.isChecked()
        self._settings.brightness = self.bright_slider.value()
        self._settings.width_ratio = self.width_slider.value() / 100.0
        self._settings.height_ratio = self.height_slider.value() / 100.0

        try:
            from core.face_analyzer import FaceAnalyzer
            analyzer = FaceAnalyzer()
            lm, _, _ = analyzer.analyze(self._current_image_path)

            result = self._simulator.simulate(
                self._original_image.copy(),
                lm,
                self._settings,
            )
            self._simulated_image = result
            self.image_label.set_pixmap(numpy_to_pixmap(result))
            self.status_label.setText("✨ المحاكاة جاهزة — استمر في التعديل أو احفظ النتيجة")
        except Exception as e:
            self.status_label.setText(f"⚠️ {str(e)}")

    def _reset_settings(self):
        self.shape_combo.setCurrentIndex(0)
        self.num_spin.setValue(8)
        self.lower_check.setChecked(False)
        self.bright_slider.setValue(0)
        self.width_slider.setValue(100)
        self.height_slider.setValue(100)
        for i, btn in enumerate(self._color_buttons):
            btn.setChecked(i == 0)
        self._settings = ToothSettings()
        self._schedule_simulation()

    def _export_result(self):
        if self._simulated_image is None:
            self.status_label.setText("⚠️ لا توجد نتيجة للحفظ")
            return
        path, _ = QFileDialog.getSaveFileName(
            self, "حفظ صورة النتيجة", "smile_simulation.jpg",
            "JPEG (*.jpg);;PNG (*.png)"
        )
        if path:
            cv2.imwrite(path, self._simulated_image)
            self.status_label.setText(f"✅ تم حفظ النتيجة: {Path(path).name}")

    def _show_before_after(self):
        if self._original_image is None or self._simulated_image is None:
            self.status_label.setText("⚠️ يرجى تحميل صورة وتشغيل المحاكاة أولاً")
            return
        combined = self._simulator.create_before_after(
            self._original_image, self._simulated_image
        )
        self.image_label.set_pixmap(numpy_to_pixmap(combined))
        self.status_label.setText("👁 عرض المقارنة: بعد (يسار) | قبل (يمين)")
