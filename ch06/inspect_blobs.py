import cv2

# 判定の基準（面積の下限と上限、画素数）
AREA_MIN = 12000
AREA_MAX = 20000

img = cv2.imread("src/blob.jpg")
if img is None:
    raise FileNotFoundError("src/blob.jpg を読み込めません")
img_g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 1. 前処理：ノイズをならしてから2値化
img_g = cv2.GaussianBlur(img_g, (5, 5), 0)
ret, img_bi = cv2.threshold(img_g, 0, 255,
                          cv2.THRESH_BINARY + cv2.THRESH_OTSU)

# 2. 特徴抽出：輪郭を取り、面積を測る
contours, _ = cv2.findContours(img_bi, cv2.RETR_EXTERNAL,
                               cv2.CHAIN_APPROX_SIMPLE)

# 3. 判定と 4. 結果の出力
img_out = img.copy()
ng = 0
for i, cnt in enumerate(contours, 1):
    area = cv2.contourArea(cnt)
    ok = AREA_MIN <= area <= AREA_MAX
    ng += 0 if ok else 1
    color = (80, 200, 80) if ok else (60, 60, 255)   # OKは緑、NGは赤
    x, y, w, h = cv2.boundingRect(cnt)
    cv2.rectangle(img_out, (x, y), (x + w, y + h), color, 3)
    cv2.putText(img_out, "OK" if ok else "NG", (x, y - 6),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
    print(f"{i:2d}  面積 {area:8.0f}  {'OK' if ok else 'NG'}")

print(f"全部で{len(contours)}個、NGは{ng}個")
cv2.imshow("result", img_out)
cv2.waitKey(0)
cv2.destroyAllWindows()
