import cv2
import numpy as np

AREA_MIN, AREA_MAX = 12000, 20000


def inspect(img):
    """見つけた個数と、面積が基準から外れた個数を返す"""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (5, 5), 0)
    _, binary = cv2.threshold(
        gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    contours, _ = cv2.findContours(
        binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    areas = [cv2.contourArea(c) for c in contours]
    ng = sum(not (AREA_MIN <= a <= AREA_MAX) for a in areas)
    return len(areas), ng, binary


img = cv2.imread("src/blob.jpg")

# 実験1：写る大きさを変える（カメラとの距離が変わった場合の代わり）
for scale in [0.95, 0.98, 1.00, 1.02, 1.05]:
    test = cv2.resize(img, None, fx=scale, fy=scale)
    found, ng, _ = inspect(test)
    print(f"大きさ {scale:.2f}倍  検出{found}個  NG{ng}個")

# 実験2：全体を暗くする
found, ng, _ = inspect((img * 0.5).astype(np.uint8))
print(f"全体の明るさを半分  検出{found}個  NG{ng}個")

# 実験3：右へ行くほど暗くする（照明のむらの代わり）
shade = np.linspace(1.0, 0.3, img.shape[1])[None, :, None]
uneven = (img * shade).astype(np.uint8)
found, ng, binary = inspect(uneven)
print(f"右側だけ暗い        検出{found}個  NG{ng}個")

cv2.imshow("uneven", uneven)
cv2.imshow("binary", binary)
cv2.waitKey(0)
cv2.destroyAllWindows()
