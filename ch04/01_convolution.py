import cv2
import numpy as np

img = cv2.imread("src/dog.jpg", cv2.IMREAD_GRAYSCALE)

# 平均化のカーネル（3×3の9画素を同じ重みで足して9で割る）
kernel_avg = np.ones((3, 3)) / 9.0
img_avg = cv2.filter2D(img, -1, kernel_avg)

# 横方向の明るさの変化を取り出すカーネル（Sobelの横方向と同じ形）
kernel_x = np.array([[-1, 0, 1],
                     [-2, 0, 2],
                     [-1, 0, 1]], dtype=np.float32)
img_x = cv2.convertScaleAbs(cv2.filter2D(img, cv2.CV_32F, kernel_x))

cv2.imshow("src", img)
cv2.imshow("avg", img_avg)
cv2.imshow("x", img_x)
cv2.waitKey(0)
cv2.destroyAllWindows()
