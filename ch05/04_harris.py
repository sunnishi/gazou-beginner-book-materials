import cv2
import numpy as np

img = cv2.imread("src/castle.jpg")
img_g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# コーナーらしさを画素ごとに計算する（近傍2、Sobel3、k=0.04）
dst = cv2.cornerHarris(np.float32(img_g), 2, 3, 0.04)

# 最大値の5%より大きいところを赤く塗る
img_harris = img.copy()
img_harris[dst > 0.05 * dst.max()] = [0, 0, 255]

cv2.imshow("Harris", img_harris)
cv2.waitKey(0)
cv2.destroyAllWindows()
