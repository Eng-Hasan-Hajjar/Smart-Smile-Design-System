"""
Smart Smile Design System
نظام تصميم الابتسامة الذكي
مطوّر بواسطة: م. حسن صفوان حجار — شركة عقل رقمي
"""

import sys
import os

# Fix high-DPI on Windows
os.environ["QT_AUTO_SCREEN_SCALE_FACTOR"] = "1"
os.environ["QT_SCALE_FACTOR"] = "1"

from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt, QTranslator, QLocale
from PyQt6.QtGui import QFont, QFontDatabase, QIcon

from ui.main_window import MainWindow
from database.db_manager import DatabaseManager
from utils.app_config import AppConfig


def setup_arabic_font(app: QApplication):
    """Load and set Arabic font for the entire application."""
    font_path = os.path.join(os.path.dirname(__file__), "assets", "fonts", "Cairo-Regular.ttf")
    bold_path = os.path.join(os.path.dirname(__file__), "assets", "fonts", "Cairo-Bold.ttf")

    if os.path.exists(font_path):
        QFontDatabase.addApplicationFont(font_path)
    if os.path.exists(bold_path):
        QFontDatabase.addApplicationFont(bold_path)

    font = QFont("Cairo", 11)
    if not font.exactMatch():
        font = QFont("Segoe UI", 11)
    app.setFont(font)


def main():
    # Enable HiDPI
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )

    app = QApplication(sys.argv)
    app.setApplicationName("SmileDesign")
    app.setApplicationDisplayName("نظام تصميم الابتسامة الذكي")
    app.setOrganizationName("Aql Raqami")
    app.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

    # Setup font
    setup_arabic_font(app)

    # Initialize database
    db = DatabaseManager()
    db.initialize()

    # Load config
    config = AppConfig()

    # Launch main window
    window = MainWindow(db, config)
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
