import cv2

img = cv2.imread("src/blob.jpg")
img_g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
ret, img_bi = cv2.threshold(img_g, 50, 255, cv2.THRESH_BINARY)

# 輪郭を探す（OpenCV 4 以降は戻り値が2つ）
contours, hierarchy = cv2.findContours(img_bi, cv2.RETR_EXTERNAL,
                                       cv2.CHAIN_APPROX_NONE)
print("輪郭の数:", len(contours))

# 見つけた輪郭を水色の線で描く（-1 はすべての輪郭）
img_cnt = img.copy()
cv2.drawContours(img_cnt, contours, -1, (255, 255, 0), 4)

cv2.imshow("contours", img_cnt)
cv2.waitKey(0)
cv2.destroyAllWindows()
