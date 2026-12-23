import cv2
import numpy as np

PHOTO = "src/parts.jpg"   # 自分の写真に替える
WIDTH = 1200              # 01_count_parts.py と同じ値にする
AREA_LIMIT = 5000
REFERENCE_MM = 20.0       # 左上に置いた、大きさの分かる部品の直径

data = np.fromfile(PHOTO, dtype=np.uint8)
img = cv2.imdecode(data, cv2.IMREAD_COLOR)
if img is None:
    raise ValueError(f"画像として読めません: {PHOTO}")
h, w = img.shape[:2]
img = cv2.resize(img, (WIDTH, round(h * WIDTH / w)),
                 interpolation=cv2.INTER_AREA)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
gray = cv2.GaussianBlur(gray, (5, 5), 0)
binary = cv2.adaptiveThreshold(
    gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
    cv2.THRESH_BINARY_INV, 401, 20)
contours, _ = cv2.findContours(
    binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

# 部品ごとに、中心と、同じ面積の円の直径（画素）を求める
parts = []
for c in contours:
    area = cv2.contourArea(c)
    if area < AREA_LIMIT:
        continue
    (x, y), _ = cv2.minEnclosingCircle(c)
    parts.append((x, y, 2 * np.sqrt(area / np.pi)))
if not parts:
    raise RuntimeError("部品が見つかりません。2値画像を確かめてください")

# 左上の角にいちばん近い部品を、基準にする
parts.sort(key=lambda p: p[0] + p[1])
mm_per_pixel = REFERENCE_MM / parts[0][2]
print(f"1画素は {mm_per_pixel:.4f} mm")

for i, (x, y, d) in enumerate(parts, 1):
    mm = d * mm_per_pixel
    print(f"{i}  直径 {d:6.1f}画素  {mm:5.1f} mm")
    text = f"{mm:.1f}"
    cv2.putText(img, text, (int(x) - 34, int(y) + 10),
                cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 220, 255), 2)

cv2.imshow("measure", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
