import cv2
import matplotlib.pyplot as plt

img = cv2.imread("src/flower.jpg", cv2.IMREAD_GRAYSCALE)

# 大津の2値化（しきい値は自動で決まるので、0を渡しておく）
ret, img_o = cv2.threshold(img, 0, 255,
                         cv2.THRESH_BINARY + cv2.THRESH_OTSU)
print("決まったしきい値:", ret)

# ヒストグラムに、決まったしきい値の線を引く
hist = cv2.calcHist([img], [0], None, [256], [0, 256])
plt.plot(hist)
plt.axvline(ret, color="red")
plt.xlim(0, 255)
plt.show()

cv2.imshow("otsu", img_o)
cv2.waitKey(0)
cv2.destroyAllWindows()
