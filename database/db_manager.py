"""
مدير قاعدة البيانات SQLite
"""

import sqlite3
import os
from pathlib import Path
from datetime import datetime
from utils.app_config import AppConfig


class DatabaseManager:
    def __init__(self):
        self.db_path = AppConfig.get_data_dir() / "smiledesign.db"
        self._conn: sqlite3.Connection | None = None

    def get_connection(self) -> sqlite3.Connection:
        if self._conn is None:
            self._conn = sqlite3.connect(str(self.db_path), check_same_thread=False)
            self._conn.row_factory = sqlite3.Row
            self._conn.execute("PRAGMA journal_mode=WAL")
            self._conn.execute("PRAGMA foreign_keys=ON")
        return self._conn

    def initialize(self):
        """إنشاء جداول قاعدة البيانات عند أول تشغيل."""
        conn = self.get_connection()
        cursor = conn.cursor()

        # جدول المرضى
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS patients (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name   TEXT NOT NULL,
                phone       TEXT,
                birth_date  TEXT,
                gender      TEXT CHECK(gender IN ('ذكر','أنثى')),
                address     TEXT,
                notes       TEXT,
                created_at  TEXT DEFAULT (datetime('now','localtime')),
                updated_at  TEXT DEFAULT (datetime('now','localtime'))
            )
        """)

        # جدول الجلسات
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS sessions (
                id              INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_id      INTEGER NOT NULL REFERENCES patients(id) ON DELETE CASCADE,
                session_date    TEXT DEFAULT (datetime('now','localtime')),
                chief_complaint TEXT,
                diagnosis       TEXT,
                treatment_plan  TEXT,
                notes           TEXT,
                status          TEXT DEFAULT 'جارية' CHECK(status IN ('جارية','مكتملة','مؤجلة','ملغاة')),
                created_at      TEXT DEFAULT (datetime('now','localtime'))
            )
        """)

        # جدول الصور
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS patient_images (
                id              INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_id      INTEGER NOT NULL REFERENCES patients(id) ON DELETE CASCADE,
                session_id      INTEGER REFERENCES sessions(id) ON DELETE SET NULL,
                image_path      TEXT NOT NULL,
                image_type      TEXT DEFAULT 'أصلية' CHECK(image_type IN ('أصلية','محللة','محاكاة','تقرير')),
                label           TEXT,
                created_at      TEXT DEFAULT (datetime('now','localtime'))
            )
        """)

        # جدول تحليلات الوجه
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS face_analyses (
                id              INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id      INTEGER NOT NULL REFERENCES sessions(id) ON DELETE CASCADE,
                image_id        INTEGER REFERENCES patient_images(id) ON DELETE SET NULL,
                landmarks_json  TEXT,
                measurements    TEXT,
                smile_line      TEXT,
                midline_offset  REAL,
                analyzed_at     TEXT DEFAULT (datetime('now','localtime'))
            )
        """)

        # جدول المحاكاة
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS simulations (
                id              INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id      INTEGER NOT NULL REFERENCES sessions(id) ON DELETE CASCADE,
                analysis_id     INTEGER REFERENCES face_analyses(id) ON DELETE SET NULL,
                original_image  TEXT,
                result_image    TEXT,
                tooth_shape     TEXT DEFAULT 'مستطيل',
                tooth_color     TEXT DEFAULT '#F5F0E8',
                settings_json   TEXT,
                created_at      TEXT DEFAULT (datetime('now','localtime'))
            )
        """)

        # جدول التقارير
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS reports (
                id              INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_id      INTEGER NOT NULL REFERENCES patients(id) ON DELETE CASCADE,
                session_id      INTEGER REFERENCES sessions(id) ON DELETE SET NULL,
                report_path     TEXT,
                report_type     TEXT DEFAULT 'خطة_علاج',
                created_at      TEXT DEFAULT (datetime('now','localtime'))
            )
        """)

        conn.commit()

    # ─── PATIENTS ────────────────────────────────────────────────────────────

    def add_patient(self, data: dict) -> int:
        conn = self.get_connection()
        cursor = conn.execute("""
            INSERT INTO patients (full_name, phone, birth_date, gender, address, notes)
            VALUES (:full_name, :phone, :birth_date, :gender, :address, :notes)
        """, data)
        conn.commit()
        return cursor.lastrowid

    def update_patient(self, patient_id: int, data: dict):
        data["id"] = patient_id
        data["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.get_connection().execute("""
            UPDATE patients
            SET full_name=:full_name, phone=:phone, birth_date=:birth_date,
                gender=:gender, address=:address, notes=:notes, updated_at=:updated_at
            WHERE id=:id
        """, data)
        self.get_connection().commit()

    def delete_patient(self, patient_id: int):
        self.get_connection().execute("DELETE FROM patients WHERE id=?", (patient_id,))
        self.get_connection().commit()

    def get_patient(self, patient_id: int) -> sqlite3.Row | None:
        return self.get_connection().execute(
            "SELECT * FROM patients WHERE id=?", (patient_id,)
        ).fetchone()

    def search_patients(self, query: str = "") -> list:
        if query:
            return self.get_connection().execute(
                "SELECT * FROM patients WHERE full_name LIKE ? OR phone LIKE ? ORDER BY created_at DESC",
                (f"%{query}%", f"%{query}%")
            ).fetchall()
        return self.get_connection().execute(
            "SELECT * FROM patients ORDER BY created_at DESC"
        ).fetchall()

    def count_patients(self) -> int:
        return self.get_connection().execute("SELECT COUNT(*) FROM patients").fetchone()[0]

    # ─── SESSIONS ────────────────────────────────────────────────────────────

    def add_session(self, data: dict) -> int:
        cursor = self.get_connection().execute("""
            INSERT INTO sessions (patient_id, chief_complaint, diagnosis, treatment_plan, notes)
            VALUES (:patient_id, :chief_complaint, :diagnosis, :treatment_plan, :notes)
        """, data)
        self.get_connection().commit()
        return cursor.lastrowid

    def get_patient_sessions(self, patient_id: int) -> list:
        return self.get_connection().execute(
            "SELECT * FROM sessions WHERE patient_id=? ORDER BY session_date DESC",
            (patient_id,)
        ).fetchall()

    def update_session_status(self, session_id: int, status: str):
        self.get_connection().execute(
            "UPDATE sessions SET status=? WHERE id=?", (status, session_id)
        )
        self.get_connection().commit()

    def count_sessions(self) -> int:
        return self.get_connection().execute("SELECT COUNT(*) FROM sessions").fetchone()[0]

    # ─── IMAGES ──────────────────────────────────────────────────────────────

    def add_image(self, data: dict) -> int:
        cursor = self.get_connection().execute("""
            INSERT INTO patient_images (patient_id, session_id, image_path, image_type, label)
            VALUES (:patient_id, :session_id, :image_path, :image_type, :label)
        """, data)
        self.get_connection().commit()
        return cursor.lastrowid

    def get_session_images(self, session_id: int) -> list:
        return self.get_connection().execute(
            "SELECT * FROM patient_images WHERE session_id=? ORDER BY created_at",
            (session_id,)
        ).fetchall()

    # ─── ANALYSIS ────────────────────────────────────────────────────────────

    def save_analysis(self, data: dict) -> int:
        cursor = self.get_connection().execute("""
            INSERT INTO face_analyses (session_id, image_id, landmarks_json, measurements, smile_line, midline_offset)
            VALUES (:session_id, :image_id, :landmarks_json, :measurements, :smile_line, :midline_offset)
        """, data)
        self.get_connection().commit()
        return cursor.lastrowid

    def get_session_analysis(self, session_id: int) -> sqlite3.Row | None:
        return self.get_connection().execute(
            "SELECT * FROM face_analyses WHERE session_id=? ORDER BY analyzed_at DESC LIMIT 1",
            (session_id,)
        ).fetchone()

    # ─── SIMULATION ──────────────────────────────────────────────────────────

    def save_simulation(self, data: dict) -> int:
        cursor = self.get_connection().execute("""
            INSERT INTO simulations (session_id, analysis_id, original_image, result_image, tooth_shape, tooth_color, settings_json)
            VALUES (:session_id, :analysis_id, :original_image, :result_image, :tooth_shape, :tooth_color, :settings_json)
        """, data)
        self.get_connection().commit()
        return cursor.lastrowid

    def get_session_simulations(self, session_id: int) -> list:
        return self.get_connection().execute(
            "SELECT * FROM simulations WHERE session_id=? ORDER BY created_at DESC",
            (session_id,)
        ).fetchall()

    # ─── DASHBOARD ───────────────────────────────────────────────────────────

    def get_dashboard_stats(self) -> dict:
        conn = self.get_connection()
        return {
            "total_patients": conn.execute("SELECT COUNT(*) FROM patients").fetchone()[0],
            "total_sessions": conn.execute("SELECT COUNT(*) FROM sessions").fetchone()[0],
            "completed_sessions": conn.execute("SELECT COUNT(*) FROM sessions WHERE status='مكتملة'").fetchone()[0],
            "total_simulations": conn.execute("SELECT COUNT(*) FROM simulations").fetchone()[0],
            "recent_patients": conn.execute(
                "SELECT * FROM patients ORDER BY created_at DESC LIMIT 5"
            ).fetchall(),
        }

    def close(self):
        if self._conn:
            self._conn.close()
            self._conn = None
