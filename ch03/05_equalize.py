import cv2
import matplotlib.pyplot as plt

img = cv2.imread("src/mountain.jpg", cv2.IMREAD_GRAYSCALE)

# ヒストグラム平坦化
img_eq = cv2.equalizeHist(img)

# 平坦化の前と後のヒストグラム
hist = cv2.calcHist([img], [0], None, [256], [0, 256])
hist_eq = cv2.calcHist([img_eq], [0], None, [256], [0, 256])
plt.plot(hist, label="before")
plt.plot(hist_eq, label="after")
plt.legend()
plt.xlim(0, 255)
plt.show()

cv2.imshow("img", img)
cv2.imshow("eq", img_eq)
cv2.waitKey(0)
cv2.destroyAllWindows()
