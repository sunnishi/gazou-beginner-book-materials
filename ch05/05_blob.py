import cv2
import numpy as np

img = cv2.imread("src/blob.jpg")
img_g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 2値化（背景より明るいところを白にする）
ret, img_bi = cv2.threshold(img_g, 50, 255, cv2.THRESH_BINARY)

# ラベリング：つながった白い領域に 1, 2, 3, ... の番号を付ける
n_labels, label_img, stats, centroids = \
    cv2.connectedComponentsWithStats(img_bi)
print("ラベルの数（背景を含む）:", n_labels)

# 領域ごとに色を塗り、中心に面積（画素数）を書く
# 面積が100画素より小さい領域は、ごみとして飛ばす
rng = np.random.default_rng(0)
colors = rng.integers(80, 256, size=(n_labels, 3)).tolist()
img_blob = np.zeros_like(img)
count = 0
for i in range(1, n_labels):          # 0 は背景なので飛ばす
    area = stats[i, cv2.CC_STAT_AREA]
    if area < 100:
        continue
    count += 1
    img_blob[label_img == i] = colors[i]
    text = str(area)
    font = cv2.FONT_HERSHEY_SIMPLEX
    (tw, th), _ = cv2.getTextSize(text, font, 0.6, 2)
    xc, yc = int(centroids[i][0]), int(centroids[i][1])
    cv2.putText(img_blob, text, (xc - tw // 2, yc + th // 2),
                font, 0.6, (0, 0, 0), 2)
    print(i, area)
print("100画素以上の領域:", count)

cv2.imshow("bi", img_bi)
cv2.imshow("blob", img_blob)
cv2.waitKey(0)
cv2.destroyAllWindows()
