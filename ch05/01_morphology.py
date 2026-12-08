import cv2
import numpy as np

img = cv2.imread("src/flower.jpg", cv2.IMREAD_GRAYSCALE)

# 2値化（花びらが白、背景が黒になる）
ret, img_th = cv2.threshold(img, 0, 255,
                          cv2.THRESH_BINARY + cv2.THRESH_OTSU)

kernel = np.ones((5, 5), dtype=np.uint8)
# 膨張・収縮・オープニング・クロージング
img_dilate = cv2.dilate(img_th, kernel)
img_erode = cv2.erode(img_th, kernel)
img_open = cv2.morphologyEx(img_th, cv2.MORPH_OPEN, kernel)
img_close = cv2.morphologyEx(img_th, cv2.MORPH_CLOSE, kernel)

cv2.imshow("th", img_th)
cv2.imshow("dilate", img_dilate)
cv2.imshow("erode", img_erode)
cv2.imshow("open", img_open)
cv2.imshow("close", img_close)
cv2.waitKey(0)
cv2.destroyAllWindows()
