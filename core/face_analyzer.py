"""
محرك تحليل الوجه باستخدام MediaPipe + OpenCV
"""

import cv2
import numpy as np
import json
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Optional


@dataclass
class FaceLandmarks:
    """النقاط التشريحية الرئيسية للوجه."""
    # نقاط العيون
    left_eye_center: tuple = (0, 0)
    right_eye_center: tuple = (0, 0)
    # الأنف
    nose_tip: tuple = (0, 0)
    nose_base: tuple = (0, 0)
    # الفم
    mouth_left: tuple = (0, 0)
    mouth_right: tuple = (0, 0)
    mouth_top: tuple = (0, 0)
    mouth_bottom: tuple = (0, 0)
    # الذقن
    chin: tuple = (0, 0)
    # الجبهة
    forehead: tuple = (0, 0)
    # إطار الوجه
    face_oval: list = None

    def to_json(self) -> str:
        d = asdict(self)
        return json.dumps(d, ensure_ascii=False)

    @classmethod
    def from_json(cls, s: str) -> "FaceLandmarks":
        d = json.loads(s)
        obj = cls(**d)
        if obj.face_oval:
            obj.face_oval = [tuple(p) for p in obj.face_oval]
        return obj


@dataclass
class FaceMeasurements:
    """قياسات الوجه التشريحية."""
    inter_eye_distance: float = 0.0      # المسافة بين العيون
    face_width: float = 0.0              # عرض الوجه
    face_height: float = 0.0             # ارتفاع الوجه
    face_ratio: float = 0.0              # نسبة الوجه (W/H)
    smile_width: float = 0.0            # عرض الابتسامة
    midline_deviation: float = 0.0       # انحراف الخط المركزي
    lip_thickness: float = 0.0           # سماكة الشفتين
    nose_to_chin: float = 0.0           # المسافة من الأنف للذقن
    upper_lower_ratio: float = 0.0       # نسبة الجزء العلوي/السفلي

    def to_json(self) -> str:
        return json.dumps(asdict(self), ensure_ascii=False)

    def to_arabic_report(self) -> dict:
        return {
            "المسافة بين العيون": f"{self.inter_eye_distance:.1f} px",
            "عرض الوجه": f"{self.face_width:.1f} px",
            "ارتفاع الوجه": f"{self.face_height:.1f} px",
            "نسبة الوجه": f"{self.face_ratio:.2f}",
            "عرض الابتسامة": f"{self.smile_width:.1f} px",
            "انحراف الخط المركزي": f"{self.midline_deviation:.1f} px",
            "سماكة الشفتين": f"{self.lip_thickness:.1f} px",
            "المسافة أنف-ذقن": f"{self.nose_to_chin:.1f} px",
            "نسبة علوي/سفلي": f"{self.upper_lower_ratio:.2f}",
        }


class FaceAnalyzer:
    """محرك التحليل الرئيسي."""

    # نقاط MediaPipe Face Mesh المهمة
    LEFT_EYE_IDX = [362, 385, 387, 263, 373, 380]
    RIGHT_EYE_IDX = [33, 160, 158, 133, 153, 144]
    NOSE_TIP_IDX = 4
    NOSE_BASE_IDX = 2
    MOUTH_LEFT_IDX = 61
    MOUTH_RIGHT_IDX = 291
    MOUTH_TOP_IDX = 13
    MOUTH_BOTTOM_IDX = 14
    CHIN_IDX = 152
    FOREHEAD_IDX = 10
    FACE_OVAL_IDX = [10, 338, 297, 332, 284, 251, 389, 356, 454,
                     323, 361, 288, 397, 365, 379, 378, 400, 377,
                     152, 148, 176, 149, 150, 136, 172, 58, 132,
                     93, 234, 127, 162, 21, 54, 103, 67, 109]

    def __init__(self):
        self._mp = None
        self._face_mesh = None
        self._initialized = False

    def _init_mediapipe(self):
        if self._initialized:
            return True
        try:
            import mediapipe as mp
            self._mp = mp
            self._face_mesh = mp.solutions.face_mesh.FaceMesh(
                static_image_mode=True,
                max_num_faces=1,
                refine_landmarks=True,
                min_detection_confidence=0.5,
            )
            self._initialized = True
            return True
        except ImportError:
            return False

    def analyze(self, image_path: str) -> tuple[Optional[FaceLandmarks], Optional[FaceMeasurements], Optional[np.ndarray]]:
        """
        تحليل صورة الوجه واستخراج النقاط والقياسات.
        يُعيد: (landmarks, measurements, annotated_image)
        """
        if not self._init_mediapipe():
            # fallback: تحليل OpenCV بسيط
            return self._fallback_analyze(image_path)

        img = cv2.imread(str(image_path))
        if img is None:
            return None, None, None

        h, w = img.shape[:2]
        rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = self._face_mesh.process(rgb)

        if not results.multi_face_landmarks:
            return None, None, None

        raw = results.multi_face_landmarks[0].landmark

        def pt(idx):
            return (int(raw[idx].x * w), int(raw[idx].y * h))

        def avg_pts(indices):
            xs = [raw[i].x * w for i in indices]
            ys = [raw[i].y * h for i in indices]
            return (int(sum(xs) / len(xs)), int(sum(ys) / len(ys)))

        lm = FaceLandmarks(
            left_eye_center=avg_pts(self.LEFT_EYE_IDX),
            right_eye_center=avg_pts(self.RIGHT_EYE_IDX),
            nose_tip=pt(self.NOSE_TIP_IDX),
            nose_base=pt(self.NOSE_BASE_IDX),
            mouth_left=pt(self.MOUTH_LEFT_IDX),
            mouth_right=pt(self.MOUTH_RIGHT_IDX),
            mouth_top=pt(self.MOUTH_TOP_IDX),
            mouth_bottom=pt(self.MOUTH_BOTTOM_IDX),
            chin=pt(self.CHIN_IDX),
            forehead=pt(self.FOREHEAD_IDX),
            face_oval=[pt(i) for i in self.FACE_OVAL_IDX],
        )

        meas = self._compute_measurements(lm, w, h)
        annotated = self._draw_annotations(img.copy(), lm, meas)

        return lm, meas, annotated

    def _compute_measurements(self, lm: FaceLandmarks, w: int, h: int) -> FaceMeasurements:
        def dist(a, b):
            return ((a[0]-b[0])**2 + (a[1]-b[1])**2) ** 0.5

        smile_w = dist(lm.mouth_left, lm.mouth_right)
        face_w = dist(lm.left_eye_center, lm.right_eye_center) * 2.5
        face_h = dist(lm.forehead, lm.chin)
        eye_dist = dist(lm.left_eye_center, lm.right_eye_center)

        mid_x = (lm.left_eye_center[0] + lm.right_eye_center[0]) / 2
        mouth_mid_x = (lm.mouth_left[0] + lm.mouth_right[0]) / 2
        midline_dev = abs(mouth_mid_x - mid_x)

        lip_thickness = dist(lm.mouth_top, lm.mouth_bottom)
        nose_to_chin = dist(lm.nose_base, lm.chin)

        upper = dist(lm.forehead, lm.nose_base)
        lower = dist(lm.nose_base, lm.chin)
        ratio = upper / lower if lower > 0 else 0

        return FaceMeasurements(
            inter_eye_distance=eye_dist,
            face_width=face_w,
            face_height=face_h,
            face_ratio=face_w / face_h if face_h > 0 else 0,
            smile_width=smile_w,
            midline_deviation=midline_dev,
            lip_thickness=lip_thickness,
            nose_to_chin=nose_to_chin,
            upper_lower_ratio=ratio,
        )

    def _draw_annotations(self, img: np.ndarray, lm: FaceLandmarks, meas: FaceMeasurements) -> np.ndarray:
        h, w = img.shape[:2]
        overlay = img.copy()

        # ── رسم بيضاوي الوجه ──
        if lm.face_oval:
            pts = np.array(lm.face_oval, dtype=np.int32)
            cv2.polylines(overlay, [pts], True, (50, 200, 130), 2, cv2.LINE_AA)

        # ── الخط المركزي ──
        mid_x = (lm.left_eye_center[0] + lm.right_eye_center[0]) // 2
        cv2.line(overlay, (mid_x, lm.forehead[1] - 20), (mid_x, lm.chin[1] + 10),
                 (50, 200, 130), 1, cv2.LINE_AA)

        # ── خط العيون ──
        eye_y = (lm.left_eye_center[1] + lm.right_eye_center[1]) // 2
        cv2.line(overlay, (int(w * 0.1), eye_y), (int(w * 0.9), eye_y),
                 (255, 255, 255), 1, cv2.LINE_AA)

        # ── الأقطاب الرئيسية ──
        key_points = {
            lm.left_eye_center: (100, 180, 255),
            lm.right_eye_center: (100, 180, 255),
            lm.nose_tip: (255, 200, 50),
            lm.mouth_left: (50, 200, 130),
            lm.mouth_right: (50, 200, 130),
            lm.chin: (200, 100, 255),
            lm.forehead: (200, 100, 255),
        }
        for pt, color in key_points.items():
            cv2.circle(overlay, pt, 5, color, -1, cv2.LINE_AA)
            cv2.circle(overlay, pt, 7, (255, 255, 255), 1, cv2.LINE_AA)

        # ── خط الابتسامة ──
        cv2.line(overlay, lm.mouth_left, lm.mouth_right, (50, 220, 150), 2, cv2.LINE_AA)

        # ── مقياس الزاوية في الأعلى ──
        bar_y = int(h * 0.78)
        bar_x1 = lm.mouth_left[0]
        bar_x2 = lm.mouth_right[0]
        num_ticks = 20
        tick_w = (bar_x2 - bar_x1) // num_ticks if bar_x2 > bar_x1 else 1
        for i in range(num_ticks + 1):
            x = bar_x1 + i * tick_w
            tick_h = 8 if i % 5 == 0 else 4
            cv2.line(overlay, (x, bar_y), (x, bar_y + tick_h), (240, 200, 80), 1)
        cv2.rectangle(overlay, (bar_x1, bar_y - 2), (bar_x2, bar_y), (240, 200, 80), -1)

        # مزج مع الشفافية
        alpha = 0.82
        result = cv2.addWeighted(overlay, alpha, img, 1 - alpha, 0)
        return result

    def _fallback_analyze(self, image_path: str):
        """تحليل بسيط باستخدام Haar Cascade إذا لم تكن MediaPipe متاحة."""
        img = cv2.imread(str(image_path))
        if img is None:
            return None, None, None
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        faces = face_cascade.detectMultiScale(gray, 1.1, 4)
        if len(faces) == 0:
            return None, None, None
        x, y, w, h = faces[0]
        center = (x + w//2, y + h//2)
        lm = FaceLandmarks(
            left_eye_center=(x + w//3, y + h//3),
            right_eye_center=(x + 2*w//3, y + h//3),
            nose_tip=center,
            mouth_left=(x + w//4, y + 2*h//3),
            mouth_right=(x + 3*w//4, y + 2*h//3),
            chin=(x + w//2, y + h),
            forehead=(x + w//2, y),
        )
        meas = self._compute_measurements(lm, img.shape[1], img.shape[0])
        annotated = img.copy()
        cv2.rectangle(annotated, (x, y), (x+w, y+h), (50, 200, 130), 2)
        return lm, meas, annotated

    def extract_mouth_region(self, image_path: str, lm: FaceLandmarks, padding: float = 0.3) -> Optional[np.ndarray]:
        """استخراج منطقة الفم للمحاكاة."""
        img = cv2.imread(str(image_path))
        if img is None or lm is None:
            return None
        h, w = img.shape[:2]
        x1 = min(lm.mouth_left[0], lm.mouth_right[0])
        x2 = max(lm.mouth_left[0], lm.mouth_right[0])
        y1 = lm.mouth_top[1]
        y2 = lm.mouth_bottom[1]
        pad_x = int((x2 - x1) * padding)
        pad_y = int((y2 - y1) * padding * 2)
        x1 = max(0, x1 - pad_x)
        x2 = min(w, x2 + pad_x)
        y1 = max(0, y1 - pad_y)
        y2 = min(h, y2 + pad_y * 2)
        return img[y1:y2, x1:x2], (x1, y1, x2, y2)

    def close(self):
        if self._face_mesh:
            self._face_mesh.close()
