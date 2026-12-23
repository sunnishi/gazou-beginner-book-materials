import cv2
import numpy as np

img = cv2.imread("src/flower.jpg")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# 取り出す青の範囲（色相, 彩度, 明度）
lower = np.array([95, 80, 80])
upper = np.array([125, 255, 255])

# 範囲に入る画素を白、それ以外を黒にする
mask = cv2.inRange(hsv, lower, upper)
print("白い画素:", cv2.countNonZero(mask))

# 白い部分だけ、元の色を残す
picked = cv2.bitwise_and(img, img, mask=mask)

cv2.imshow("mask", mask)
cv2.imshow("picked", picked)
cv2.waitKey(0)
cv2.destroyAllWindows()
