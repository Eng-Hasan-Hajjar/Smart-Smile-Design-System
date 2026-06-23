"""
إعدادات التطبيق العامة
"""

import json
import os
from pathlib import Path


class AppConfig:
    APP_NAME = "نظام تصميم الابتسامة الذكي"
    APP_VERSION = "1.0.0"
    DEVELOPER = "م. حسن صفوان حجار — عقل رقمي"

    # Colors (used by stylesheet too)
    COLOR_PRIMARY = "#0F6E56"
    COLOR_PRIMARY_LIGHT = "#1D9E75"
    COLOR_PRIMARY_DARK = "#0A4F3E"
    COLOR_SECONDARY = "#E1F5EE"
    COLOR_BG = "#F5F7F6"
    COLOR_BG_DARK = "#1A1A2E"
    COLOR_WHITE = "#FFFFFF"
    COLOR_TEXT = "#1A1A1A"
    COLOR_TEXT_MUTED = "#6B7280"
    COLOR_DANGER = "#DC2626"
    COLOR_WARNING = "#D97706"
    COLOR_BORDER = "#D1D5DB"
    COLOR_SIDEBAR = "#0F6E56"

    def __init__(self):
        self.config_dir = Path.home() / ".smiledesign"
        self.config_file = self.config_dir / "config.json"
        self.config_dir.mkdir(exist_ok=True)
        self._data = self._load()

    def _load(self) -> dict:
        if self.config_file.exists():
            try:
                with open(self.config_file, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                pass
        return {"clinic_name": "عيادة الأسنان التجميلية", "doctor_name": ""}

    def save(self):
        with open(self.config_file, "w", encoding="utf-8") as f:
            json.dump(self._data, f, ensure_ascii=False, indent=2)

    def get(self, key: str, default=None):
        return self._data.get(key, default)

    def set(self, key: str, value):
        self._data[key] = value
        self.save()

    @property
    def clinic_name(self) -> str:
        return self._data.get("clinic_name", "عيادة الأسنان التجميلية")

    @property
    def doctor_name(self) -> str:
        return self._data.get("doctor_name", "")

    @staticmethod
    def get_data_dir() -> Path:
        d = Path.home() / ".smiledesign" / "data"
        d.mkdir(parents=True, exist_ok=True)
        return d

    @staticmethod
    def get_images_dir() -> Path:
        d = Path.home() / ".smiledesign" / "images"
        d.mkdir(parents=True, exist_ok=True)
        return d
