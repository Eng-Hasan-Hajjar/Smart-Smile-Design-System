"""
محرك محاكاة الابتسامة
"""

import cv2
import numpy as np
from typing import Optional
from dataclasses import dataclass
from core.face_analyzer import FaceLandmarks


@dataclass
class ToothSettings:
    """إعدادات الأسنان للمحاكاة."""
    shape: str = "مستطيل"       # مستطيل، بيضاوي، مثلثي، مربع
    color: tuple = (245, 240, 232)  # BGR — أبيض عاجي
    color_name: str = "أبيض عاجي"
    width_ratio: float = 1.0        # نسبة العرض
    height_ratio: float = 1.0       # نسبة الارتفاع
    show_upper: bool = True          # إظهار الأسنان العلوية
    show_lower: bool = False         # إظهار الأسنان السفلية
    num_upper: int = 8               # عدد الأسنان العلوية المرئية
    brightness: int = 0              # زيادة السطوع (-50 to 50)
    gap: int = 1                     # الفراغ بين الأسنان


# ألوان الأسنان القياسية
TOOTH_COLORS = {
    "أبيض ناصع":   (255, 252, 248),
    "أبيض عاجي":   (245, 240, 232),
    "أبيض طبيعي":  (235, 228, 215),
    "أصفر فاتح":   (220, 210, 185),
    "بيج":          (205, 195, 170),
}

# أشكال الأسنان
TOOTH_SHAPES = ["مستطيل", "بيضاوي", "مثلثي", "مربع", "متموج"]


class SmileSimulator:
    """محرك محاكاة رسم الأسنان على صورة الوجه."""

    def simulate(
        self,
        image: np.ndarray,
        landmarks: FaceLandmarks,
        settings: ToothSettings,
    ) -> np.ndarray:
        """
        رسم محاكاة الأسنان على الصورة.
        يُعيد نسخة معدّلة من الصورة.
        """
        result = image.copy()
        h, w = result.shape[:2]

        if landmarks is None:
            return result

        # حساب منطقة الفم
        ml = landmarks.mouth_left
        mr = landmarks.mouth_right
        mt = landmarks.mouth_top
        mb = landmarks.mouth_bottom

        smile_w = abs(mr[0] - ml[0])
        smile_h = abs(mb[1] - mt[1])

        if smile_w < 10 or smile_h < 5:
            return result

        # رسم الأسنان العلوية
        if settings.show_upper:
            result = self._draw_teeth_row(
                result, ml, mr, mt, mb,
                settings, is_upper=True
            )

        # رسم الأسنان السفلية
        if settings.show_lower:
            result = self._draw_teeth_row(
                result, ml, mr, mt, mb,
                settings, is_upper=False
            )

        return result

    def _draw_teeth_row(
        self,
        img: np.ndarray,
        mouth_left: tuple,
        mouth_right: tuple,
        mouth_top: tuple,
        mouth_bottom: tuple,
        settings: ToothSettings,
        is_upper: bool,
    ) -> np.ndarray:
        n = settings.num_upper
        total_w = abs(mouth_right[0] - mouth_left[0])
        gap = settings.gap

        tooth_w = int((total_w - (n - 1) * gap) / n)
        if tooth_w < 4:
            return img

        smile_h = abs(mouth_bottom[1] - mouth_top[1])
        tooth_h = int(smile_h * 0.48 * settings.height_ratio)

        start_x = min(mouth_left[0], mouth_right[0])

        if is_upper:
            y1 = mouth_top[1] + int(smile_h * 0.04)
            y2 = y1 + tooth_h
        else:
            y2 = mouth_bottom[1] - int(smile_h * 0.04)
            y1 = y2 - tooth_h

        color = settings.color
        if settings.brightness != 0:
            color = tuple(
                max(0, min(255, c + settings.brightness))
                for c in color
            )

        for i in range(n):
            x1 = start_x + i * (tooth_w + gap)
            x2 = x1 + tooth_w

            # تعديل حجم الأسنان الجانبية (أصغر قليلاً)
            scale = 1.0
            mid = n / 2
            dist_from_center = abs(i - (mid - 0.5))
            if dist_from_center > mid * 0.5:
                scale = max(0.75, 1.0 - (dist_from_center / mid) * 0.25)
            adj_h = int(tooth_h * scale)

            if is_upper:
                ty1, ty2 = y1, y1 + adj_h
            else:
                ty1, ty2 = y2 - adj_h, y2

            self._draw_single_tooth(img, x1, ty1, x2, ty2, color, settings.shape, is_upper)

        return img

    def _draw_single_tooth(
        self,
        img: np.ndarray,
        x1: int, y1: int,
        x2: int, y2: int,
        color: tuple,
        shape: str,
        is_upper: bool,
    ):
        overlay = img.copy()
        w = x2 - x1
        h = y2 - y1

        if shape == "مستطيل":
            radius = int(min(w, h) * 0.18)
            pts = self._rounded_rect_pts(x1, y1, x2, y2, radius, is_upper)
            cv2.fillPoly(overlay, [pts], color)
            cv2.polylines(overlay, [pts], True, (200, 195, 185), 1, cv2.LINE_AA)

        elif shape == "بيضاوي":
            cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
            rx, ry = w // 2, h // 2
            cv2.ellipse(overlay, (cx, cy), (rx, ry), 0, 0, 360, color, -1, cv2.LINE_AA)
            cv2.ellipse(overlay, (cx, cy), (rx, ry), 0, 0, 360, (200, 195, 185), 1, cv2.LINE_AA)

        elif shape == "مثلثي":
            if is_upper:
                pts = np.array([[x1, y2], [x2, y2], [(x1+x2)//2, y1]], np.int32)
            else:
                pts = np.array([[x1, y1], [x2, y1], [(x1+x2)//2, y2]], np.int32)
            cv2.fillPoly(overlay, [pts], color)
            cv2.polylines(overlay, [pts], True, (200, 195, 185), 1, cv2.LINE_AA)

        elif shape == "مربع":
            cv2.rectangle(overlay, (x1, y1), (x2, y2), color, -1)
            cv2.rectangle(overlay, (x1, y1), (x2, y2), (200, 195, 185), 1)

        elif shape == "متموج":
            radius = int(min(w, h) * 0.28)
            pts = self._rounded_rect_pts(x1, y1, x2, y2, radius, is_upper)
            cv2.fillPoly(overlay, [pts], color)
            cv2.polylines(overlay, [pts], True, (200, 195, 185), 1, cv2.LINE_AA)

        # إضافة بريق على الأسنان
        self._add_shine(overlay, x1, y1, x2, y2, is_upper)
        cv2.addWeighted(overlay, 0.88, img, 0.12, 0, img)

    def _rounded_rect_pts(self, x1, y1, x2, y2, r, is_upper: bool) -> np.ndarray:
        """نقاط مستطيل بزوايا مدورة."""
        r = min(r, (x2-x1)//2, (y2-y1)//2)
        pts = []
        # زاوية علوية يسرى
        for angle in range(180, 270):
            pts.append([x1 + r + int(r * np.cos(np.radians(angle))),
                        y1 + r + int(r * np.sin(np.radians(angle)))])
        # زاوية علوية يمنى
        for angle in range(270, 360):
            pts.append([x2 - r + int(r * np.cos(np.radians(angle))),
                        y1 + r + int(r * np.sin(np.radians(angle)))])
        # زاوية سفلية يمنى
        for angle in range(0, 90):
            pts.append([x2 - r + int(r * np.cos(np.radians(angle))),
                        y2 - r + int(r * np.sin(np.radians(angle)))])
        # زاوية سفلية يسرى
        for angle in range(90, 180):
            pts.append([x1 + r + int(r * np.cos(np.radians(angle))),
                        y2 - r + int(r * np.sin(np.radians(angle)))])
        return np.array(pts, dtype=np.int32)

    def _add_shine(self, img, x1, y1, x2, y2, is_upper: bool):
        """إضافة بريق ناعم على سطح السن."""
        shine_w = max(1, (x2 - x1) // 3)
        shine_h = max(1, (y2 - y1) // 4)
        shine_x = x1 + (x2 - x1) // 4
        if is_upper:
            shine_y = y1 + 2
        else:
            shine_y = y2 - shine_h - 2

        shine = img.copy()
        cv2.ellipse(shine, (shine_x + shine_w//2, shine_y + shine_h//2),
                    (shine_w//2, shine_h//2), 0, 0, 360,
                    (255, 255, 255), -1, cv2.LINE_AA)
        cv2.addWeighted(shine, 0.25, img, 0.75, 0, img)

    def create_before_after(self, original: np.ndarray, simulated: np.ndarray) -> np.ndarray:
        """إنشاء صورة مقارنة قبل/بعد."""
        h = max(original.shape[0], simulated.shape[0])
        w_orig = original.shape[1]
        w_sim = simulated.shape[1]

        # تغيير الحجم إذا لزم
        if original.shape[0] != h:
            original = cv2.resize(original, (w_orig, h))
        if simulated.shape[0] != h:
            simulated = cv2.resize(simulated, (w_sim, h))

        # إنشاء الصورة المدمجة
        divider = np.ones((h, 4, 3), dtype=np.uint8) * 80
        combined = np.hstack([simulated, divider, original])

        # إضافة تسميات عربية
        font = cv2.FONT_HERSHEY_SIMPLEX
        h_c, w_c = combined.shape[:2]

        # تسمية "بعد"
        cv2.rectangle(combined, (10, 10), (120, 44), (50, 200, 130), -1, cv2.LINE_AA)
        cv2.putText(combined, "After", (20, 35), font, 0.8, (255,255,255), 2, cv2.LINE_AA)

        # تسمية "قبل"
        cv2.rectangle(combined, (w_sim + 14, 10), (w_sim + 130, 44), (100, 100, 100), -1, cv2.LINE_AA)
        cv2.putText(combined, "Before", (w_sim + 20, 35), font, 0.8, (255,255,255), 2, cv2.LINE_AA)

        return combined
