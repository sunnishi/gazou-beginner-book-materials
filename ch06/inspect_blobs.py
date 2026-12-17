import cv2

AREA_MIN, AREA_MAX = 12000, 20000
EXPECTED = 10
img = cv2.imread("src/blob.jpg")
if img is None:
    raise FileNotFoundError("src/blob.jpg を読み込めません")

# 1. 暗い背景から、明るい図形を取り出す
img_g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
img_g = cv2.GaussianBlur(img_g, (5, 5), 0)
ret, img_bi = cv2.threshold(
    img_g, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
contours, _ = cv2.findContours(
    img_bi, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

# 2. 個々の輪郭の面積を調べる
img_out = img.copy()
ng = 0
edge = False
height, width = img_bi.shape
for i, cnt in enumerate(contours, 1):
    area = cv2.contourArea(cnt)
    ok = AREA_MIN <= area <= AREA_MAX
    if not ok:
        ng += 1
    label = "OK" if ok else "NG"
    color = (80, 200, 80) if ok else (60, 60, 255)
    x, y, w, h = cv2.boundingRect(cnt)
    if x == 0 or y == 0 or x + w == width or y + h == height:
        edge = True
    end = (x + w - 1, y + h - 1)
    cv2.rectangle(img_out, (x, y), end, color, 3)
    cv2.putText(img_out, label, (x, max(21, y - 6)),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
    print(f"{i:2d}  面積 {area:8.1f}  {label}")

# 3. 画像全体を判定する
print(f"全部で{len(contours)}個、NGは{ng}個")
if len(contours) != EXPECTED or edge:
    result = "HOLD"
else:
    result = "NG" if ng else "OK"
print("画像全体:", result)
cv2.imshow("binary", img_bi)
cv2.imshow("result - " + result, img_out)
cv2.waitKey(0)
cv2.destroyAllWindows()
