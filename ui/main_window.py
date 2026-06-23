"""
النافذة الرئيسية للتطبيق
"""

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
    QLabel, QPushButton, QFrame, QStackedWidget, QStatusBar,
    QSizePolicy, QSpacerItem
)
from PyQt6.QtCore import Qt, QSize, pyqtSignal
from PyQt6.QtGui import QIcon, QFont, QPixmap, QColor

from ui.styles.theme import MAIN_STYLESHEET
from ui.pages.dashboard_page import DashboardPage
from ui.pages.patients_page import PatientsPage
from ui.pages.sessions_page import SessionsPage
from ui.pages.analysis_page import AnalysisPage
from ui.pages.simulation_page import SimulationPage
from ui.pages.reports_page import ReportsPage
from ui.pages.settings_page import SettingsPage
from database.db_manager import DatabaseManager
from utils.app_config import AppConfig


class SidebarButton(QPushButton):
    def __init__(self, icon_text: str, label: str, parent=None):
        super().__init__(parent)
        self.setObjectName("sidebar_btn")
        self.setCheckable(True)
        self.setText(f"  {icon_text}   {label}")
        self.setFixedHeight(46)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)


class MainWindow(QMainWindow):
    def __init__(self, db: DatabaseManager, config: AppConfig):
        super().__init__()
        self.db = db
        self.config = config
        self._setup_window()
        self._build_ui()
        self.setStyleSheet(MAIN_STYLESHEET)
        self._nav_buttons[0].setChecked(True)

    def _setup_window(self):
        self.setWindowTitle(AppConfig.APP_NAME)
        self.setMinimumSize(1200, 750)
        self.resize(1400, 860)
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

    def _build_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        root_layout = QHBoxLayout(central)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        # ── الشريط الجانبي ──────────────────────────────────────
        sidebar = self._build_sidebar()
        root_layout.addWidget(sidebar)

        # ── المنطقة الرئيسية ──────────────────────────────────────
        main_area = QWidget()
        main_layout = QVBoxLayout(main_area)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        topbar = self._build_topbar()
        main_layout.addWidget(topbar)

        self.stack = QStackedWidget()
        self._init_pages()
        main_layout.addWidget(self.stack)

        root_layout.addWidget(main_area)

        # شريط الحالة
        status = QStatusBar()
        status.showMessage(f"  {AppConfig.APP_NAME}  |  الإصدار {AppConfig.APP_VERSION}  |  {AppConfig.DEVELOPER}")
        self.setStatusBar(status)

    def _build_sidebar(self) -> QWidget:
        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(230)
        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(0, 0, 0, 16)
        layout.setSpacing(0)

        # الشعار
        logo_widget = QWidget()
        logo_widget.setStyleSheet("background-color: rgba(0,0,0,0.15);")
        logo_layout = QVBoxLayout(logo_widget)
        logo_layout.setContentsMargins(16, 18, 16, 18)
        logo_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        icon_lbl = QLabel("🦷")
        icon_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon_lbl.setStyleSheet("font-size: 36px; background: transparent;")

        title_lbl = QLabel("تصميم الابتسامة")
        title_lbl.setObjectName("sidebar_logo_label")
        title_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)

        sub_lbl = QLabel("Smart Smile Design")
        sub_lbl.setObjectName("sidebar_sub_label")
        sub_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)

        logo_layout.addWidget(icon_lbl)
        logo_layout.addWidget(title_lbl)
        logo_layout.addWidget(sub_lbl)
        layout.addWidget(logo_widget)

        # فاصل
        layout.addSpacing(12)

        # أزرار التنقل
        nav_items = [
            ("🏠", "لوحة التحكم"),
            ("👤", "المرضى"),
            ("📋", "الجلسات"),
            ("🔬", "تحليل الوجه"),
            ("✨", "محاكاة الابتسامة"),
            ("📄", "التقارير"),
        ]

        self._nav_buttons = []
        self._btn_group = []
        for icon, label in nav_items:
            btn = SidebarButton(icon, label)
            btn.clicked.connect(self._on_nav_clicked)
            layout.addWidget(btn)
            self._nav_buttons.append(btn)

        layout.addStretch()

        # فاصل
        divider = QFrame()
        divider.setObjectName("sidebar_divider")
        divider.setFixedHeight(1)
        layout.addWidget(divider)
        layout.addSpacing(8)

        # زر الإعدادات
        settings_btn = SidebarButton("⚙️", "الإعدادات")
        settings_btn.clicked.connect(self._on_settings_clicked)
        layout.addWidget(settings_btn)
        self._settings_btn = settings_btn

        # معلومات المطور
        dev_lbl = QLabel("عقل رقمي © 2026")
        dev_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        dev_lbl.setStyleSheet("color: rgba(255,255,255,0.35); font-size: 10px; background: transparent; padding-top: 8px;")
        layout.addWidget(dev_lbl)

        return sidebar

    def _build_topbar(self) -> QWidget:
        topbar = QFrame()
        topbar.setObjectName("topbar")
        layout = QHBoxLayout(topbar)
        layout.setContentsMargins(24, 0, 24, 0)

        self.page_title = QLabel("لوحة التحكم")
        self.page_title.setObjectName("page_title")
        layout.addWidget(self.page_title)

        layout.addStretch()

        clinic_lbl = QLabel(f"🏥  {self.config.clinic_name}")
        clinic_lbl.setObjectName("clinic_label")
        layout.addWidget(clinic_lbl)

        return topbar

    def _init_pages(self):
        self.dashboard_page = DashboardPage(self.db, self.config)
        self.patients_page = PatientsPage(self.db, self.config)
        self.sessions_page = SessionsPage(self.db, self.config)
        self.analysis_page = AnalysisPage(self.db, self.config)
        self.simulation_page = SimulationPage(self.db, self.config)
        self.reports_page = ReportsPage(self.db, self.config)
        self.settings_page = SettingsPage(self.db, self.config)

        for page in [
            self.dashboard_page, self.patients_page, self.sessions_page,
            self.analysis_page, self.simulation_page, self.reports_page,
            self.settings_page,
        ]:
            self.stack.addWidget(page)

    PAGE_TITLES = [
        "لوحة التحكم", "المرضى", "الجلسات",
        "تحليل الوجه", "محاكاة الابتسامة", "التقارير",
    ]

    def _on_nav_clicked(self):
        clicked = self.sender()
        for i, btn in enumerate(self._nav_buttons):
            btn.setChecked(btn is clicked)
        idx = self._nav_buttons.index(clicked)
        self.stack.setCurrentIndex(idx)
        self.page_title.setText(self.PAGE_TITLES[idx])
        # Refresh page data when switching
        page = self.stack.currentWidget()
        if hasattr(page, "refresh"):
            page.refresh()

    def _on_settings_clicked(self):
        for btn in self._nav_buttons:
            btn.setChecked(False)
        self._settings_btn.setChecked(True)
        self.stack.setCurrentIndex(6)
        self.page_title.setText("الإعدادات")

    def navigate_to(self, page_index: int, patient_id: int = None):
        """التنقل برمجياً إلى صفحة معينة."""
        self._nav_buttons[page_index].click()
        page = self.stack.widget(page_index)
        if patient_id and hasattr(page, "set_patient"):
            page.set_patient(patient_id)

    def closeEvent(self, event):
        self.db.close()
        event.accept()
