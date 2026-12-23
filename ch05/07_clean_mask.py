import cv2
import numpy as np

img = cv2.imread("src/flower.jpg")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
mask = cv2.inRange(hsv, np.array([95, 80, 80]),
                   np.array([125, 255, 255]))
print("取り出した直後:", cv2.connectedComponents(mask)[0] - 1, "個")

# 1. オープニングで、小さな点と細いつながりを消す
kernel = np.ones((5, 5), dtype=np.uint8)
opened = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
print("オープニングの後:", cv2.connectedComponents(opened)[0] - 1, "個")

# 2. いちばん大きい領域だけを残す
n, label_img, stats, _ = cv2.connectedComponentsWithStats(opened)
areas = stats[1:, cv2.CC_STAT_AREA]      # 0番の背景を除く
largest = 1 + int(np.argmax(areas))
flower = np.where(label_img == largest, 255, 0).astype(np.uint8)
print("残した花の面積:", int(areas.max()), "画素")

cv2.imshow("mask", mask)
cv2.imshow("opened", opened)
cv2.imshow("flower", flower)
cv2.imshow("cut", cv2.bitwise_and(img, img, mask=flower))
cv2.waitKey(0)
cv2.destroyAllWindows()
