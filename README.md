<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Cairo&size=32&duration=3000&pause=1000&color=0F6E56&center=true&vCenter=true&width=700&lines=🦷+Smart+Smile+Design+System;نظام+تصميم+الابتسامة+الذكي;AI-Powered+Dental+Cosmetic+Software" alt="Typing SVG" />

<br/>

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![PyQt6](https://img.shields.io/badge/PyQt6-6.6+-41CD52?style=for-the-badge&logo=qt&logoColor=white)](https://riverbankcomputing.com/software/pyqt/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.9+-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org)
[![MediaPipe](https://img.shields.io/badge/MediaPipe-0.10+-FF6F00?style=for-the-badge&logo=google&logoColor=white)](https://mediapipe.dev)
[![SQLite](https://img.shields.io/badge/SQLite-3-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://sqlite.org)
[![Windows](https://img.shields.io/badge/Windows-10%2F11-0078D6?style=for-the-badge&logo=windows&logoColor=white)](https://microsoft.com/windows)

<br/>

[![Version](https://img.shields.io/badge/Version-1.0.0-0F6E56?style=flat-square)](https://github.com/Eng-Hasan-Hajjar/SmileDesign)
[![License](https://img.shields.io/badge/License-Proprietary-red?style=flat-square)](LICENSE)
[![Lines of Code](https://img.shields.io/badge/Lines%20of%20Code-3%2C370+-brightgreen?style=flat-square)](https://github.com/Eng-Hasan-Hajjar/SmileDesign)
[![Files](https://img.shields.io/badge/Python%20Files-23-blue?style=flat-square)](https://github.com/Eng-Hasan-Hajjar/SmileDesign)
[![Language](https://img.shields.io/badge/UI%20Language-Arabic%20RTL-orange?style=flat-square)](https://github.com/Eng-Hasan-Hajjar/SmileDesign)

<br/>

> **An intelligent desktop application for cosmetic dentists — powered by AI face analysis and real-time smile simulation.**
>
> **تطبيق سطح مكتب ذكي لأطباء الأسنان التجميلية — مدعوم بتحليل الوجه بالذكاء الاصطناعي ومحاكاة الابتسامة الفورية.**

<br/>

---

**[🇬🇧 English](#english-documentation) · [🇸🇦 العربية](#arabic-documentation-الوثائق-العربية)**

---

</div>

<br/>

---

# 🇬🇧 English Documentation

<br/>

## 📋 Table of Contents

- [Overview](#-overview)
- [The Problem & Solution](#-the-problem--solution)
- [Key Features](#-key-features)
- [Tech Stack](#-tech-stack)
- [Project Architecture](#-project-architecture)
- [AI Engine — Face Analysis](#-ai-engine--face-analysis)
- [AI Engine — Smile Simulation](#-ai-engine--smile-simulation)
- [Database Schema](#-database-schema)
- [UI Pages](#-ui-pages)
- [Design System](#-design-system)
- [Installation & Setup](#-installation--setup)
- [Roadmap](#-roadmap)
- [Known Issues](#-known-issues)
- [About the Developer](#-about-the-developer)

---

## 🎯 Overview

**SmileDesign** is a professional, fully offline desktop application built for cosmetic dentists. It enables practitioners to:

1. Import a patient's frontal face photograph
2. Automatically detect anatomical landmarks using Google MediaPipe (468-point Face Mesh)
3. Overlay a realistic tooth simulation directly on the patient's face in real-time
4. Present a before/after comparison to the patient **before any clinical procedure begins**
5. Manage complete patient records, sessions, analyses, simulations, and PDF reports — all in one system

The entire interface is built in **Arabic with full RTL layout**, designed specifically for Arabic-speaking dental clinics.

| Property | Value |
|----------|-------|
| **Type** | Desktop Application (offline, local) |
| **Platform** | Windows 10 / 11 (64-bit) |
| **Language** | Python 3.11+ |
| **UI Framework** | PyQt6 |
| **UI Language** | Arabic — full RTL |
| **Version** | 1.0.0 |
| **Status** | Phase 1 complete — active development |
| **Owner** | Eng. Hassan Safwan Hajjar |
| **Company** | Aql Raqami (عقل رقمي) — Aleppo, Syria |

---

## 🔍 The Problem & Solution

### The Problem
In cosmetic dentistry, patients **cannot visualize the expected outcome** before treatment begins. This leads to:
- Patient objections after irreversible preparation steps
- Costly modifications post-execution
- Reduced patient satisfaction and trust

### The Solution
SmileDesign gives the dentist a **visual communication tool** to:
- Show the patient exactly what their smile will look like after treatment
- Adjust tooth shape, size, and color based on patient preferences
- Align treatment plans with realistic expectations before any work starts

### vs. Commercial Alternatives

| Feature | SmileDesign | DSD / Smile Design Pro |
|---------|-------------|----------------------|
| Cost | One-time (custom build) | $200–$500/month subscription |
| Ownership | 100% — doctor owns the software | License only, no ownership |
| Internet Required | ❌ No — fully offline | ✅ Yes — always-on required |
| Language | Arabic (full RTL) | English only |
| Customization | Unlimited | Fixed feature set |
| Data Privacy | 100% local on clinic device | Cloud-based, external servers |

---

## ✨ Key Features

### 🔬 AI Face Analysis
- **468-point Face Mesh** via Google MediaPipe
- Extracts **11 anatomical landmarks**: eye centers, nose tip/base, mouth corners, lips, chin, forehead, face oval
- Computes **9 facial measurements**: inter-eye distance, face width/height ratio, smile width, midline deviation, lip thickness, and more
- Draws an annotated overlay: face oval, central axis, eye line, smile line, measurement scale
- **Automatic fallback** to OpenCV Haar Cascade if MediaPipe is unavailable
- Runs in a **separate QThread** to keep the UI fully responsive

### ✨ Real-Time Smile Simulation
- Draws simulated teeth directly onto the patient photo
- **5 tooth shapes**: Rectangle, Oval, Triangular, Square, Wavy
- **5 tooth colors**: Bright White, Ivory, Natural White, Light Yellow, Beige
- Adjustable **width ratio** (60%–140%), **height ratio** (60%–140%), and **brightness** (-50 to +50)
- Variable **number of visible teeth** (4–12) and optional lower teeth
- **QTimer(120ms) debounce** — smooth real-time preview as sliders move
- **Before/After** side-by-side comparison image generator

### 👥 Patient Management (Full CRUD)
- Add, edit, delete, and search patients by name or phone
- Fields: full name, phone, birth date, gender, address, notes
- Cascade deletion: removing a patient removes all linked sessions, images, analyses, and simulations

### 📋 Session Management
- Create clinical sessions linked to patients
- Track: chief complaint, diagnosis, treatment plan, notes
- Status workflow: Active → Completed / Postponed / Cancelled
- Filter sessions by status

### 📄 PDF Report Export
- Generate professional patient reports via ReportLab
- Preview report content before exporting
- Saves report path in database

### ⚙️ Clinic Settings
- Configurable clinic name, doctor name, phone, address
- Stored in `~/.smiledesign/config.json`
- Database path display and statistics

---

## 🛠 Tech Stack

```
┌─────────────────────────────────────────────────────┐
│                   UI Layer                           │
│  PyQt6 6.6+  ·  Cairo Arabic Font  ·  RTL Layout   │
│  QMainWindow · QStackedWidget · QSplitter · QThread │
└────────────────────────┬────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────┐
│                  Core / AI Layer                     │
│  MediaPipe 0.10  ·  OpenCV 4.9  ·  NumPy 1.26      │
│  FaceAnalyzer  ·  SmileSimulator  ·  AnalysisWorker │
└────────────────────────┬────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────┐
│                  Data Layer                          │
│  SQLite 3  ·  WAL Mode  ·  Foreign Keys ON          │
│  DatabaseManager  ·  6 Tables  ·  JSON columns      │
└────────────────────────┬────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────┐
│                  Output Layer                        │
│  ReportLab 4.1  ·  cv2.imwrite  ·  QFileDialog     │
└─────────────────────────────────────────────────────┘
```

| Library | Version | Purpose |
|---------|---------|---------|
| **PyQt6** | ≥ 6.6.0 | Desktop UI framework |
| **opencv-python** | ≥ 4.9.0 | Image processing, annotation drawing, Haar fallback |
| **mediapipe** | ≥ 0.10.9 | 468-point Face Mesh landmark detection |
| **numpy** | ≥ 1.26.0 | Array operations on image data |
| **Pillow** | ≥ 10.2.0 | Supplementary image handling |
| **scikit-image** | ≥ 0.22.0 | Future image enhancement algorithms |
| **reportlab** | ≥ 4.1.0 | PDF report generation |
| **python-dateutil** | ≥ 2.8.2 | Date parsing |
| **Babel** | ≥ 2.14.0 | Arabic date formatting |
| **SQLite 3** | built-in | Local relational database |

---

## 🏗 Project Architecture

```
SmileDesign/
│
├── main.py                      # Entry point — QApplication, RTL, Font, DB init
├── requirements.txt             # All dependencies with pinned versions
├── setup.bat                    # One-click Windows setup (venv + pip install)
├── run.bat                      # One-click launch script
│
├── core/                        # AI & Business Logic Layer
│   ├── face_analyzer.py         # MediaPipe face analysis engine (298 lines)
│   └── smile_simulator.py       # Tooth simulation rendering engine (258 lines)
│
├── database/
│   └── db_manager.py            # SQLite manager — all queries, schema (250 lines)
│
├── ui/
│   ├── main_window.py           # Root window — sidebar + topbar + stack (226 lines)
│   ├── pages/
│   │   ├── dashboard_page.py    # Stats cards + recent patients table (136 lines)
│   │   ├── patients_page.py     # Full CRUD patient management (195 lines)
│   │   ├── sessions_page.py     # Clinical session management (199 lines)
│   │   ├── analysis_page.py     # Face analysis page — QThread worker (330 lines)
│   │   ├── simulation_page.py   # ⭐ Real-time smile simulation (373 lines)
│   │   ├── reports_page.py      # PDF report generator (199 lines)
│   │   └── settings_page.py     # Clinic configuration (113 lines)
│   ├── dialogs/
│   │   └── patient_dialog.py    # Add/edit patient modal (154 lines)
│   └── styles/
│       └── theme.py             # 493-line unified Qt Stylesheet
│
├── utils/
│   └── app_config.py            # App constants, paths, config persistence (74 lines)
│
└── assets/
    ├── fonts/                   # Cairo-Regular.ttf, Cairo-Bold.ttf
    ├── icons/
    └── images/

# Stats: 23 Python files · 3,370 lines of code
```

---

## 🧠 AI Engine — Face Analysis

### `core/face_analyzer.py`

#### Data Structures

```python
@dataclass
class FaceLandmarks:
    left_eye_center:  tuple   # avg of MediaPipe pts [362,385,387,263,373,380]
    right_eye_center: tuple   # avg of MediaPipe pts [33,160,158,133,153,144]
    nose_tip:         tuple   # MediaPipe #4
    nose_base:        tuple   # MediaPipe #2
    mouth_left:       tuple   # MediaPipe #61
    mouth_right:      tuple   # MediaPipe #291
    mouth_top:        tuple   # MediaPipe #13
    mouth_bottom:     tuple   # MediaPipe #14
    chin:             tuple   # MediaPipe #152
    forehead:         tuple   # MediaPipe #10
    face_oval:        list    # 36 points tracing face boundary
    # Serialization: .to_json() / .from_json()

@dataclass
class FaceMeasurements:
    inter_eye_distance:  float   # Distance between eye centers
    face_width:          float   # inter_eye_distance × 2.5
    face_height:         float   # forehead → chin
    face_ratio:          float   # face_width / face_height
    smile_width:         float   # mouth_left → mouth_right
    midline_deviation:   float   # |x_eye_midpoint − x_mouth_midpoint|
    lip_thickness:       float   # mouth_top → mouth_bottom
    nose_to_chin:        float   # nose_base → chin
    upper_lower_ratio:   float   # (forehead→nose) / (nose→chin)
    # .to_json() / .to_arabic_report() → dict
```

#### Algorithm: `FaceAnalyzer.analyze(image_path)`

```
Input:   image_path: str
Returns: (FaceLandmarks | None, FaceMeasurements | None, annotated_BGR | None)

Steps:
  1. cv2.imread(image_path) → BGR image
  2. cvtColor BGR → RGB
  3. MediaPipe FaceMesh(static_image_mode=True, refine_landmarks=True, max_faces=1)
  4. Extract normalized landmark coordinates → scale to pixel space
  5. Average 6 pts per eye for stable eye centers
  6. Build FaceLandmarks dataclass
  7. _compute_measurements() → 9 geometric calculations
  8. _draw_annotations():
       • cv2.polylines  → face oval (green dashed)
       • cv2.line       → vertical midline + horizontal eye line
       • cv2.circle     → key landmarks (color-coded by type)
       • cv2.line       → smile line (mouth_left → mouth_right)
       • Graduated scale bar at mouth region
       • cv2.addWeighted(alpha=0.82) → soft overlay blend
  9. Return (landmarks, measurements, annotated_image)

Fallback: If mediapipe import fails →
  cv2.CascadeClassifier(haarcascade_frontalface_default.xml)
  Basic bounding box detection, estimated landmark positions
  No exception raised — graceful degradation
```

#### Threading Model

```python
class AnalysisWorker(QThread):
    finished = pyqtSignal(object, object, object)  # (landmarks, measurements, image)
    error    = pyqtSignal(str)
    # Runs FaceAnalyzer.analyze() in background thread
    # UI remains fully interactive during analysis
    # Emits finished or error signal on completion
```

---

## 🦷 AI Engine — Smile Simulation

### `core/smile_simulator.py`

#### Tooth Configuration

```python
@dataclass
class ToothSettings:
    shape:        str   = "Rectangle"  # Rectangle|Oval|Triangular|Square|Wavy
    color:        tuple = (245,240,232) # BGR — Ivory White (default)
    color_name:   str   = "Ivory White"
    width_ratio:  float = 1.0           # 0.6 → 1.4  (60% → 140%)
    height_ratio: float = 1.0           # 0.6 → 1.4
    show_upper:   bool  = True
    show_lower:   bool  = False
    num_upper:    int   = 8             # 4 → 12 teeth visible
    brightness:   int   = 0            # −50 → +50
    gap:          int   = 1            # pixels between teeth

TOOTH_COLORS = {
    "Bright White":   (255, 252, 248),
    "Ivory White":    (245, 240, 232),
    "Natural White":  (235, 228, 215),
    "Light Yellow":   (220, 210, 185),
    "Beige":          (205, 195, 170),
}
```

#### Rendering Algorithm

```
Input:   image(np.ndarray), landmarks(FaceLandmarks), settings(ToothSettings)
Returns: modified image (np.ndarray)

Steps:
  1. Extract mouth window: (mouth_left, mouth_right, mouth_top, mouth_bottom)
  2. Validate window dimensions (min 10px wide, 5px tall)
  3. For upper/lower row → _draw_teeth_row():
     a. tooth_w = (smile_width − (n−1)×gap) / n
     b. tooth_h = smile_height × 0.48 × height_ratio
     c. Side teeth scaling: scale decreases with distance from center
        scale = max(0.75, 1.0 − (dist_from_center/mid)×0.25)
     d. Per tooth → _draw_single_tooth(shape):
        • Rectangle → _rounded_rect_pts() + cv2.fillPoly
        • Oval      → cv2.ellipse
        • Triangle  → apex up/down based on upper/lower row
        • Square    → cv2.rectangle
        • Wavy      → rounded_rect with larger corner radius
        + _add_shine(): white semi-transparent ellipse highlight
        + cv2.addWeighted(alpha=0.88) blends with original
  4. Return modified image

Before/After:
  create_before_after(original, simulated):
    → hstack([simulated | 4px gray divider | original])
    → "After" label (green) / "Before" label (gray)
```

#### Real-Time Update Cycle

```
User moves any control (slider, combo, spin, checkbox, color button)
  → _on_setting_changed() / _on_color_selected()
  → _schedule_simulation()
  → QTimer.start(120ms)  [resets if another change arrives within 120ms]
  → [timer fires] _run_simulation()
  → FaceAnalyzer.analyze(cached_image_path)  [landmark re-extraction]
  → SmileSimulator.simulate(original_image, landmarks, new_settings)
  → ImageLabel.set_pixmap(numpy_to_pixmap(result))
  → User sees updated preview
```

---

## 🗄 Database Schema

**Engine:** SQLite 3 (Python built-in)
**Settings:** `PRAGMA journal_mode=WAL` · `PRAGMA foreign_keys=ON`
**Path:** `~/.smiledesign/data/smiledesign.db`

```sql
┌─────────────────────────────────────────────────────────────────┐
│                        SCHEMA OVERVIEW                          │
├──────────────────┬──────────────────────────────────────────────┤
│ Table            │ Description                                  │
├──────────────────┼──────────────────────────────────────────────┤
│ patients         │ Root entity — all patient data               │
│ sessions         │ Clinical sessions per patient                │
│ patient_images   │ Image file paths linked to patient/session   │
│ face_analyses    │ AI analysis results stored as JSON           │
│ simulations      │ Simulation results + settings JSON           │
│ reports          │ Generated PDF report paths                   │
└──────────────────┴──────────────────────────────────────────────┘

Relationships:
patients ──< sessions ──< face_analyses
    │              └──< simulations
    ├──< patient_images
    └──< reports
```

```sql
-- patients
CREATE TABLE patients (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name  TEXT NOT NULL,
    phone      TEXT,
    birth_date TEXT,                          -- YYYY-MM-DD
    gender     TEXT CHECK(gender IN ('ذكر','أنثى')),
    address    TEXT,
    notes      TEXT,
    created_at TEXT DEFAULT (datetime('now','localtime')),
    updated_at TEXT DEFAULT (datetime('now','localtime'))
);

-- sessions
CREATE TABLE sessions (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id      INTEGER NOT NULL REFERENCES patients(id) ON DELETE CASCADE,
    session_date    TEXT DEFAULT (datetime('now','localtime')),
    chief_complaint TEXT,
    diagnosis       TEXT,
    treatment_plan  TEXT,
    notes           TEXT,
    status          TEXT DEFAULT 'جارية'
                    CHECK(status IN ('جارية','مكتملة','مؤجلة','ملغاة'))
);

-- face_analyses
CREATE TABLE face_analyses (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id     INTEGER NOT NULL REFERENCES sessions(id) ON DELETE CASCADE,
    image_id       INTEGER REFERENCES patient_images(id) ON DELETE SET NULL,
    landmarks_json TEXT,      -- FaceLandmarks serialized to JSON
    measurements   TEXT,      -- FaceMeasurements serialized to JSON
    smile_line     TEXT,      -- Doctor's notes on smile line
    midline_offset REAL       -- Midline deviation in pixels
);

-- simulations
CREATE TABLE simulations (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id     INTEGER NOT NULL REFERENCES sessions(id) ON DELETE CASCADE,
    analysis_id    INTEGER REFERENCES face_analyses(id) ON DELETE SET NULL,
    original_image TEXT,      -- Source image path
    result_image   TEXT,      -- Exported result image path
    tooth_shape    TEXT,
    tooth_color    TEXT,      -- Color name string
    settings_json  TEXT       -- Full ToothSettings serialized to JSON
);
```

---

## 📺 UI Pages

### Navigation Architecture

```
MainWindow
├── sidebar (fixed 230px, bg #0F6E56)
│   ├── Logo block (🦷 icon + title)
│   ├── 6× SidebarButton (checkable, RTL)
│   └── Settings button
└── main_area
    ├── topbar (60px, white, dynamic page title)
    └── QStackedWidget (7 pages, index 0–6)
        ├── [0] DashboardPage
        ├── [1] PatientsPage
        ├── [2] SessionsPage
        ├── [3] AnalysisPage
        ├── [4] SimulationPage  ← core feature
        ├── [5] ReportsPage
        └── [6] SettingsPage
```

### Page Summary

| Page | Key Components | Main Actions |
|------|---------------|--------------|
| **Dashboard** | 4× StatCard, recent patients table | Auto-refresh on navigate |
| **Patients** | Search box, 7-col table, inline action buttons | Add/Edit/Delete via dialog |
| **Sessions** | Status filter, 6-col table | Add session, mark complete |
| **Analysis** | Image tabs, QThread worker, measurements table | Load image → Analyze → Save |
| **Simulation** | Controls panel (scroll), real-time preview | Load → Adjust → Export/Save |
| **Reports** | Patient/session selector, text preview | Generate PDF |
| **Settings** | Clinic info form | Save to config.json |

---

## 🎨 Design System

**File:** `ui/styles/theme.py` — 493 lines of Qt Stylesheet

### Color Palette

| Token | Hex | Usage |
|-------|-----|-------|
| `Primary` | `#0F6E56` | Sidebar, buttons, headers |
| `Primary Hover` | `#1D9E75` | Button hover states |
| `Primary Dark` | `#0A4F3E` | Button pressed |
| `Secondary` | `#E1F5EE` | Badges, card accents, selection |
| `Background` | `#F0F4F2` | App background |
| `Surface` | `#FFFFFF` | Cards, dialogs, panels |
| `Border` | `#E8EFed` | Card borders |
| `Text Primary` | `#1A1A1A` | Body text |
| `Text Muted` | `#6B7280` | Labels, hints |
| `Danger` | `#DC2626` | Delete actions |
| `Warning` | `#D97706` | Alert states |

### Typography
- **Primary font:** Cairo (Arabic) — loaded from `assets/fonts/`
- **Fallback:** Segoe UI (Windows system font)
- **Base size:** 13px — scales with system DPI
- **RTL:** Applied globally via `app.setLayoutDirection()`

---

## 🚀 Installation & Setup

### Prerequisites
- Python **3.11** or **3.12** (recommended)
- Windows **10 / 11** (64-bit)
- ~2 GB disk space (for ML libraries)

### Quick Start

```batch
:: Step 1 — Run setup (first time only)
setup.bat
:: Creates venv + installs all requirements

:: Step 2 — Launch the application
run.bat
```

### Manual Setup

```batch
python -m venv venv
venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
python main.py
```

### MediaPipe Troubleshooting

```batch
:: If mediapipe fails to install
pip install mediapipe==0.10.9 --no-deps
pip install protobuf==3.20.3
```

### Data Location
All user data is stored in the user's home directory — no registry, no admin rights needed:
```
~/.smiledesign/
├── data/smiledesign.db    ← SQLite database
├── images/                ← Patient images
└── config.json            ← Clinic settings
```

---

## 🗺 Roadmap

### Phase 2 — Planned
- [ ] **Full patient detail view** — all sessions, images, analyses in one unified screen
- [ ] **Improved tooth rendering** — follow actual smile curve using Bézier fitting
- [ ] **Landmark cache** — reuse analysis results between Analysis and Simulation pages
- [ ] **PDF with images** — embed before/after photos in exported PDF via ReportLab
- [ ] **Zoom & pan** — `QWheelEvent` + transform matrix on `ImageLabel`
- [ ] **Annotated overlay text** — label midline, smile line, anatomical zones on analysis image
- [ ] **Auto-backup** — SQLite backup on application close
- [ ] **Direct print** — print simulation result without PDF intermediate step
- [ ] **Cross-page navigation** — wire up `MainWindow.navigate_to(page, patient_id)`

### Known Code Improvements Needed

```python
# 1. smile_simulator.py → _draw_teeth_row()
#    Current: teeth drawn on a flat horizontal baseline
#    Needed:  calculate smile line angle → rotate tooth grid accordingly

# 2. simulation_page.py → _run_simulation()
#    Current: calls FaceAnalyzer.analyze() on every slider change (expensive)
#    Needed:  cache landmarks after first analysis, only re-render teeth

# 3. reports_page.py → _export_pdf()
#    Current: exports patient data table only
#    Needed:  add before/after image pair in ReportLab page layout

# 4. analysis_page.py ↔ simulation_page.py
#    Current: user must reload image in each page separately
#    Needed:  shared session-level state manager
```

---

## 🐛 Known Issues

| Issue | Likely Cause | Fix |
|-------|-------------|-----|
| No teeth rendered | Face landmarks not detected | Use a clear, front-facing photo with good lighting |
| Brief UI freeze | Simulation runs on main thread | Normal — fast operation; analysis uses QThread correctly |
| `mediapipe` import error | `protobuf` version conflict | `pip install protobuf==3.20.3` |
| Arabic font garbled | Missing Cairo.ttf | Place `Cairo-Regular.ttf` in `assets/fonts/` |
| PDF export empty | Invalid image paths in DB | Verify image paths saved during session |
| White screen on launch | HiDPI scaling issue | Check `QT_SCALE_FACTOR=1` in `main.py` |

---

## 📐 Code Conventions

```
1. All code comments written in Arabic
2. Class names:    PascalCase (English)
3. Function names: snake_case (English)
4. Constants:      UPPER_CASE in AppConfig
5. Every UI page:  inherits QWidget, implements refresh()
6. Inter-page comm: pyqtSignal only — no direct page references
7. SQL queries:    parameterized only — no string formatting
8. File paths:     pathlib.Path() always — no raw str concatenation
9. Errors:         shown in status_label — no dialogs except delete confirmation
10. All UI files:  setLayoutDirection(RTL) where needed
```

---

## 👨‍💻 About the Developer

<div align="center">

| | |
|--|--|
| **Name** | Eng. Hassan Safwan Hajjar (م. حسن صفوان حجار) |
| **Role** | Founder & CEO, Full-Stack Developer |
| **Company** | Aql Raqami — عقل رقمي (Digital Mind) |
| **Location** | Aleppo, Syria |
| **GitHub** | [@Eng-Hasan-Hajjar](https://github.com/Eng-Hasan-Hajjar) |
| **Specialization** | Full-Stack · Automation Systems · AI Integration · ERP |
| **Tech Stack** | Python · PyQt6 · Laravel · Vue.js · OpenCV · ASP.NET Core |

</div>

---

<br/>

---

---

<br/>

# 🇸🇦 Arabic Documentation — الوثائق العربية

<div dir="rtl">

<br/>

## 📋 فهرس المحتويات

- [نظرة عامة](#-نظرة-عامة)
- [المشكلة والحل](#-المشكلة-والحل)
- [الميزات الرئيسية](#-الميزات-الرئيسية)
- [المكدس التقني](#-المكدس-التقني)
- [هيكل المشروع](#-هيكل-المشروع)
- [محرك الذكاء الاصطناعي — تحليل الوجه](#-محرك-الذكاء-الاصطناعي--تحليل-الوجه)
- [محرك الذكاء الاصطناعي — محاكاة الابتسامة](#-محرك-الذكاء-الاصطناعي--محاكاة-الابتسامة)
- [قاعدة البيانات](#-قاعدة-البيانات)
- [صفحات التطبيق](#-صفحات-التطبيق)
- [نظام التصميم](#-نظام-التصميم)
- [التثبيت والتشغيل](#-التثبيت-والتشغيل)
- [خارطة الطريق](#-خارطة-الطريق)
- [عن المطوّر](#-عن-المطوّر)

---

## 🎯 نظرة عامة

**SmileDesign** هو تطبيق سطح مكتب احترافي يعمل بالكامل بدون إنترنت، مُصمَّم خصيصاً لأطباء الأسنان التجميلية. يُمكّن الطبيب من:

1. استيراد صورة أمامية لوجه المريض
2. الكشف التلقائي عن النقاط التشريحية باستخدام Google MediaPipe (شبكة 468 نقطة)
3. عرض محاكاة واقعية للأسنان مباشرةً على صورة المريض الفعلية وفي الوقت الحقيقي
4. تقديم مقارنة قبل/بعد للمريض **قبل البدء بأي إجراء سريري**
5. إدارة سجلات المرضى والجلسات والتحليلات والمحاكاة والتقارير PDF — كل شيء في نظام واحد

الواجهة بالكامل مبنية باللغة **العربية مع تخطيط RTL كامل**، مصممة خصيصاً للعيادات العربية.

| الحقل | القيمة |
|-------|--------|
| **النوع** | Desktop Application (محلي، بدون إنترنت) |
| **المنصة** | Windows 10 / 11 (64-bit) |
| **اللغة** | Python 3.11+ |
| **إطار الواجهة** | PyQt6 |
| **لغة الواجهة** | عربية — RTL كامل |
| **الإصدار** | 1.0.0 |
| **الحالة** | المرحلة الأولى مكتملة — قيد التطوير النشط |
| **صاحب المشروع** | م. حسن صفوان حجار |
| **الشركة** | عقل رقمي — Aql Raqami، حلب، سوريا |

---

## 🔍 المشكلة والحل

### المشكلة
في طب الأسنان التجميلي، **لا يستطيع المريض تخيّل نتيجة العلاج قبل البدء به**، مما يؤدي إلى:
- اعتراضات المريض بعد خطوات التحضير غير القابلة للتراجع
- تعديلات مكلفة بعد التنفيذ
- انخفاض رضا المريض وثقته بالطبيب

### الحل
يمنح SmileDesign الطبيب **أداة تواصل بصرية** للمريض:
- عرض الابتسامة المتوقعة بعد العلاج بدقة واقعية
- تعديل شكل ولون وحجم الأسنان حسب تفضيلات المريض
- مزامنة خطة العلاج مع توقعات واقعية قبل البدء

### مقارنة بالبدائل التجارية

| المعيار | SmileDesign | DSD / Smile Design Pro |
|---------|-------------|----------------------|
| التكلفة | مرة واحدة (مشروع مخصص) | 200–500 $ شهرياً |
| الملكية | 100% — الطبيب يمتلك البرنامج | ترخيص فقط، لا ملكية |
| الاتصال بالإنترنت | ❌ غير مطلوب — يعمل offline | ✅ مطلوب باستمرار |
| اللغة | عربية كاملة RTL | إنجليزية فقط |
| التخصيص | غير محدود | ميزات ثابتة |
| خصوصية البيانات | 100% محلية على جهاز العيادة | سحابية — خوادم خارجية |

---

## ✨ الميزات الرئيسية

### 🔬 تحليل الوجه بالذكاء الاصطناعي
- **شبكة 468 نقطة** عبر Google MediaPipe Face Mesh
- استخراج **11 نقطة تشريحية رئيسية**: مراكز العيون، طرف وقاعدة الأنف، زوايا الفم، الشفتين، الذقن، الجبهة، محيط الوجه
- حساب **9 قياسات وجهية**: المسافة بين العيون، نسبة عرض/ارتفاع الوجه، عرض الابتسامة، انحراف الخط المركزي، سماكة الشفتين، والمزيد
- رسم طبقة توضيحية: المحيط البيضاوي، المحور المركزي، خط العيون، خط الابتسامة، مقياس تدريجي
- **Fallback تلقائي** لـ OpenCV Haar Cascade عند غياب MediaPipe
- يعمل في **QThread منفصل** للحفاظ على استجابة الواجهة الكاملة

### ✨ محاكاة الابتسامة الفورية
- رسم أسنان محاكاة مباشرة على صورة المريض
- **5 أشكال للأسنان**: مستطيل، بيضاوي، مثلثي، مربع، متموج
- **5 ألوان**: أبيض ناصع، أبيض عاجي، أبيض طبيعي، أصفر فاتح، بيج
- تحكم في **نسبة العرض** (60%–140%)، **نسبة الارتفاع** (60%–140%)، والـ**سطوع** (-50 إلى +50)
- **عدد الأسنان المرئية** قابل للضبط (4–12) مع خيار الأسنان السفلية
- **QTimer(120ms) debounce** — معاينة سلسة أثناء تحريك السلايدر
- مولّد صورة **مقارنة قبل/بعد** جانبية

### 👥 إدارة المرضى (CRUD كامل)
- إضافة، تعديل، حذف، والبحث عن المرضى بالاسم أو الهاتف
- حقول: الاسم الكامل، الهاتف، تاريخ الميلاد، الجنس، العنوان، الملاحظات
- حذف متتالي: حذف المريض يحذف جميع جلساته وصوره وتحليلاته ومحاكاته

### 📋 إدارة الجلسات
- إنشاء جلسات سريرية مرتبطة بالمرضى
- تتبع: الشكوى الرئيسية، التشخيص، خطة العلاج، الملاحظات
- سير العمل: جارية → مكتملة / مؤجلة / ملغاة
- فلترة الجلسات حسب الحالة

### 📄 تصدير تقارير PDF
- إنشاء تقارير احترافية للمرضى عبر ReportLab
- معاينة محتوى التقرير قبل التصدير

### ⚙️ إعدادات العيادة
- اسم العيادة، اسم الطبيب، الهاتف، العنوان
- تخزين في `~/.smiledesign/config.json`

---

## 🛠 المكدس التقني

| المكتبة | الإصدار | الاستخدام |
|---------|---------|----------|
| **PyQt6** | ≥ 6.6.0 | إطار واجهة سطح المكتب |
| **opencv-python** | ≥ 4.9.0 | معالجة الصور، رسم التعليقات، Haar fallback |
| **mediapipe** | ≥ 0.10.9 | كشف نقاط الوجه (468 نقطة) |
| **numpy** | ≥ 1.26.0 | عمليات المصفوفات على بيانات الصور |
| **Pillow** | ≥ 10.2.0 | معالجة صور إضافية |
| **scikit-image** | ≥ 0.22.0 | خوارزميات تحسين الصور (مستقبلاً) |
| **reportlab** | ≥ 4.1.0 | إنشاء تقارير PDF |
| **SQLite 3** | مدمج | قاعدة بيانات محلية |

---

## 🏗 هيكل المشروع

```
SmileDesign/
│
├── main.py                      # نقطة الدخول — QApplication + RTL + Font + DB
├── requirements.txt             # جميع المتطلبات بالإصدارات
├── setup.bat                    # إعداد تلقائي بنقرة واحدة
├── run.bat                      # تشغيل سريع
│
├── core/                        # طبقة الذكاء الاصطناعي والمنطق
│   ├── face_analyzer.py         # محرك تحليل الوجه (298 سطر)
│   └── smile_simulator.py       # محرك محاكاة الأسنان (258 سطر)
│
├── database/
│   └── db_manager.py            # مدير SQLite — جميع الاستعلامات (250 سطر)
│
├── ui/
│   ├── main_window.py           # النافذة الجذر — sidebar + topbar + stack
│   ├── pages/
│   │   ├── dashboard_page.py    # لوحة التحكم والإحصاءات
│   │   ├── patients_page.py     # إدارة المرضى CRUD كامل
│   │   ├── sessions_page.py     # إدارة الجلسات الطبية
│   │   ├── analysis_page.py     # تحليل الوجه — QThread worker
│   │   ├── simulation_page.py   # ⭐ محاكاة الابتسامة الفورية
│   │   ├── reports_page.py      # مولّد تقارير PDF
│   │   └── settings_page.py     # إعدادات العيادة
│   ├── dialogs/
│   │   └── patient_dialog.py    # نافذة إضافة/تعديل مريض
│   └── styles/
│       └── theme.py             # 493 سطر Qt Stylesheet موحّد
│
├── utils/
│   └── app_config.py            # ثوابت التطبيق، المسارات، الإعدادات
│
└── assets/
    ├── fonts/                   # Cairo-Regular.ttf, Cairo-Bold.ttf
    ├── icons/
    └── images/

# الإحصاءات: 23 ملف Python · 3,370 سطر كود
```

---

## 🧠 محرك الذكاء الاصطناعي — تحليل الوجه

### هياكل البيانات

```python
@dataclass
class FaceLandmarks:
    left_eye_center:  tuple   # متوسط 6 نقاط MediaPipe [362,385,387,263,373,380]
    right_eye_center: tuple   # متوسط 6 نقاط MediaPipe [33,160,158,133,153,144]
    nose_tip:         tuple   # النقطة #4
    nose_base:        tuple   # النقطة #2
    mouth_left:       tuple   # النقطة #61
    mouth_right:      tuple   # النقطة #291
    mouth_top:        tuple   # النقطة #13
    mouth_bottom:     tuple   # النقطة #14
    chin:             tuple   # النقطة #152
    forehead:         tuple   # النقطة #10
    face_oval:        list    # 36 نقطة لمحيط الوجه
    # + to_json() / from_json() للتسلسل وحفظ في قاعدة البيانات

@dataclass
class FaceMeasurements:
    inter_eye_distance:  float   # المسافة بين مركزي العينين
    face_width:          float   # inter_eye_distance × 2.5
    face_height:         float   # جبهة → ذقن
    face_ratio:          float   # face_width / face_height
    smile_width:         float   # mouth_left → mouth_right
    midline_deviation:   float   # |x_وسط_العيون − x_وسط_الفم|
    lip_thickness:       float   # mouth_top → mouth_bottom
    nose_to_chin:        float   # قاعدة الأنف → الذقن
    upper_lower_ratio:   float   # (جبهة→أنف) / (أنف→ذقن)
```

### خوارزمية التحليل

```
المدخل:  image_path: str
المخرج: (FaceLandmarks | None, FaceMeasurements | None, صورة_محلّلة | None)

الخطوات:
  1. تحميل الصورة بـ cv2.imread
  2. تحويل BGR → RGB
  3. تمرير الصورة لـ MediaPipe FaceMesh (468 نقطة، refine_landmarks=True)
  4. استخراج الإحداثيات وتحويلها لمساحة البكسل
  5. حساب متوسط 6 نقاط لكل عين للحصول على مركز ثابت
  6. بناء FaceLandmarks dataclass
  7. _compute_measurements() ← 9 حسابات هندسية
  8. _draw_annotations() ← رسم الطبقة التوضيحية:
       • cv2.polylines → المحيط البيضاوي (أخضر)
       • cv2.line → الخط المركزي + خط العيون الأفقي
       • cv2.circle → النقاط الرئيسية (ملونة حسب النوع)
       • cv2.line → خط الابتسامة
       • مقياس تدريجي عند منطقة الفم
       • cv2.addWeighted(alpha=0.82) للدمج الناعم
  9. إرجاع النتائج الثلاثة

Fallback: عند فشل import mediapipe →
  cv2.CascadeClassifier(haarcascade_frontalface_default.xml)
  تقدير مواقع النقاط من مستطيل الوجه المكتشف
  لا exception — تدهور سلس في الأداء
```

---

## 🦷 محرك الذكاء الاصطناعي — محاكاة الابتسامة

### إعدادات الأسنان

```python
@dataclass
class ToothSettings:
    shape:        str   = "مستطيل"     # مستطيل|بيضاوي|مثلثي|مربع|متموج
    color:        tuple = (245,240,232) # BGR — أبيض عاجي
    width_ratio:  float = 1.0           # 0.6 → 1.4
    height_ratio: float = 1.0           # 0.6 → 1.4
    show_upper:   bool  = True
    show_lower:   bool  = False
    num_upper:    int   = 8             # 4 → 12 سن مرئي
    brightness:   int   = 0             # -50 → +50
    gap:          int   = 1             # بكسل بين الأسنان
```

### خوارزمية المحاكاة

```
المدخل:  صورة(np.ndarray), نقاط(FaceLandmarks), إعدادات(ToothSettings)
المخرج: صورة معدّلة (np.ndarray)

الخطوات:
  1. استخراج نافذة الفم من النقاط التشريحية
  2. للصف العلوي/السفلي → _draw_teeth_row():
     أ. tooth_w = (عرض_الابتسامة - (n-1)×gap) / n
     ب. tooth_h = ارتفاع_الفم × 0.48 × height_ratio
     ج. تصغير الأسنان الجانبية تدريجياً (scale حسب البعد عن المركز)
     د. لكل سن → _draw_single_tooth(shape):
        • مستطيل: زوايا مدورة + cv2.fillPoly
        • بيضاوي: cv2.ellipse
        • مثلثي: نقاط مثلث أعلى/أسفل حسب الصف
        • مربع: cv2.rectangle
        • متموج: مستطيل مدور بنصف قطر أكبر
        + _add_shine(): بريق أبيض شفاف على كل سن
        + cv2.addWeighted(0.88) للدمج
  3. إرجاع الصورة المعدّلة
```

### دورة التحديث الفوري

```
المستخدم يحرّك أي control (سلايدر، combo، لون...)
  → _schedule_simulation()
  → QTimer.start(120ms)  [يُعاد ضبطه عند كل تغيير جديد]
  → [انتهاء التايمر] _run_simulation()
  → FaceAnalyzer.analyze(مسار_الصورة)
  → SmileSimulator.simulate(الصورة_الأصلية, النقاط, الإعدادات_الجديدة)
  → image_label.set_pixmap(numpy_to_pixmap(النتيجة))
  → المستخدم يرى المعاينة المحدّثة فوراً
```

---

## 🗄 قاعدة البيانات

**المحرك:** SQLite 3 مدمج في Python
**الإعدادات:** `PRAGMA journal_mode=WAL` · `PRAGMA foreign_keys=ON`
**المسار:** `~/.smiledesign/data/smiledesign.db`

```
العلاقات:
patients ──< sessions ──< face_analyses
    │              └──< simulations
    ├──< patient_images
    └──< reports
```

| الجدول | الوصف |
|--------|-------|
| `patients` | الجدول الجذر — بيانات المرضى |
| `sessions` | الجلسات الطبية لكل مريض |
| `patient_images` | مسارات الصور مرتبطة بالمريض/الجلسة |
| `face_analyses` | نتائج التحليل كـ JSON |
| `simulations` | نتائج المحاكاة + الإعدادات كـ JSON |
| `reports` | مسارات ملفات PDF المُصدَرة |

---

## 📺 صفحات التطبيق

| الصفحة | المكونات الرئيسية | الإجراءات |
|--------|-----------------|----------|
| **لوحة التحكم** | 4 بطاقات إحصاء، جدول آخر المرضى | تحديث تلقائي عند التنقل |
| **المرضى** | صندوق بحث، جدول 7 أعمدة، أزرار إجراء | إضافة/تعديل/حذف عبر dialog |
| **الجلسات** | فلتر الحالة، جدول 6 أعمدة | إضافة جلسة، تعيين كمكتملة |
| **تحليل الوجه** | تبديل الصور، QThread worker، جدول القياسات | تحميل → تحليل → حفظ |
| **المحاكاة** | لوحة تحكم scroll، معاينة فورية | تحميل → تعديل → تصدير |
| **التقارير** | اختيار مريض/جلسة، معاينة نصية | إنشاء PDF |
| **الإعدادات** | نموذج معلومات العيادة | حفظ في config.json |

---

## 🎨 نظام التصميم

**الملف:** `ui/styles/theme.py` — 493 سطر Qt Stylesheet

| الرمز | القيمة | الاستخدام |
|-------|--------|----------|
| Primary | `#0F6E56` | الشريط الجانبي، الأزرار، العناوين |
| Primary Hover | `#1D9E75` | حالات hover |
| Primary Dark | `#0A4F3E` | حالة pressed |
| Secondary | `#E1F5EE` | الشارات، ألوان التحديد |
| Background | `#F0F4F2` | خلفية التطبيق |
| Surface | `#FFFFFF` | الكروت والحوارات |
| Text | `#1A1A1A` | النص الرئيسي |
| Muted | `#6B7280` | النص الثانوي |
| Danger | `#DC2626` | إجراءات الحذف |

---

## 🚀 التثبيت والتشغيل

### المتطلبات
- Python **3.11** أو **3.12** (موصى به)
- Windows **10 / 11** (64-bit)
- مساحة قرص: ~2 GB (للمكتبات)

### بدء سريع

```batch
:: الخطوة 1 — الإعداد (مرة واحدة فقط)
setup.bat

:: الخطوة 2 — تشغيل التطبيق
run.bat
```

### حل مشكلة MediaPipe

```batch
pip install mediapipe==0.10.9 --no-deps
pip install protobuf==3.20.3
```

### مسار البيانات
```
~/.smiledesign/
├── data/smiledesign.db    ← قاعدة البيانات
├── images/                ← صور المرضى
└── config.json            ← إعدادات العيادة
```

---

## 🗺 خارطة الطريق

### المرحلة 2 — مُخطَّط لها
- [ ] نافذة تفاصيل المريض الشاملة
- [ ] تحسين رسم الأسنان (تتبع منحنى الابتسامة بـ Bézier)
- [ ] cache لنتائج التحليل بين الصفحتين
- [ ] تقرير PDF مع صور قبل/بعد
- [ ] تكبير/تصغير الصورة بالماوس
- [ ] تعليقات توضيحية على الصورة المحللة
- [ ] نسخ احتياطي تلقائي لقاعدة البيانات
- [ ] طباعة مباشرة

---

## 👨‍💻 عن المطوّر

<div align="center">

| | |
|--|--|
| **الاسم** | م. حسن صفوان حجار |
| **الدور** | مؤسس ومدير تنفيذي، مطوّر Full-Stack |
| **الشركة** | عقل رقمي — Aql Raqami |
| **الموقع** | حلب، سوريا |
| **GitHub** | [@Eng-Hasan-Hajjar](https://github.com/Eng-Hasan-Hajjar) |
| **التخصص** | Full-Stack · أنظمة الأتمتة · تكامل الذكاء الاصطناعي · ERP |
| **المكدس** | Python · PyQt6 · Laravel · Vue.js · OpenCV · ASP.NET Core |

</div>

</div>

---

<br/>

<div align="center">

---

**Built with ❤️ by [Eng. Hassan Safwan Hajjar](https://github.com/Eng-Hasan-Hajjar)**

**© 2026 [Aql Raqami — عقل رقمي](https://github.com/Eng-Hasan-Hajjar) · All Rights Reserved**

*SmileDesign v1.0.0 · Aleppo, Syria · June 2026*

</div>