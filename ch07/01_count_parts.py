import cv2
import numpy as np

PHOTO = "src/parts.jpg"   # 自分の写真に替える
WIDTH = 1200              # 横幅をこの画素数にそろえる
AREA_LIMIT = 5000         # これより小さい領域はごみとみなす


def read_photo(path, width):
    """日本語のファイル名でも読めるようにし、横幅をそろえる"""
    data = np.fromfile(path, dtype=np.uint8)
    img = cv2.imdecode(data, cv2.IMREAD_COLOR)
    if img is None:
        raise ValueError(f"画像として読めません: {path}")
    h, w = img.shape[:2]
    return cv2.resize(img, (width, round(h * width / w)),
                      interpolation=cv2.INTER_AREA)


def count(binary):
    """小さなごみを除いて、白い領域の輪郭を返す"""
    contours, _ = cv2.findContours(
        binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    return [c for c in contours if cv2.contourArea(c) >= AREA_LIMIT]


img = read_photo(PHOTO, WIDTH)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
gray = cv2.GaussianBlur(gray, (5, 5), 0)

# 白い紙に黒い部品なので、INV で部品を白くする
_, otsu = cv2.threshold(
    gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
adaptive = cv2.adaptiveThreshold(
    gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
    cv2.THRESH_BINARY_INV, 401, 20)
print("大津の2値化:", len(count(otsu)), "個")
print("適応的2値化:", len(count(adaptive)), "個")

result = img.copy()
cv2.drawContours(result, count(adaptive), -1, (0, 200, 255), 4)
cv2.imshow("otsu", otsu)
cv2.imshow("adaptive", adaptive)
cv2.imshow("result", result)
cv2.waitKey(0)
cv2.destroyAllWindows()
