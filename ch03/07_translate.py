import cv2
import numpy as np

img = cv2.imread("src/swan.jpg")
h, w = img.shape[:2]

# 右へ50画素、下へ50画素ずらす
dx, dy = 50, 50
afn_mat = np.float32([[1, 0, dx], [0, 1, dy]])
img_trans = cv2.warpAffine(img, afn_mat, (w, h))

cv2.imshow("trans", img_trans)
cv2.waitKey(0)
cv2.destroyAllWindows()
