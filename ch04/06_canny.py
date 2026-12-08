import cv2

img = cv2.imread("src/castle.jpg", cv2.IMREAD_GRAYSCALE)

# 二つのしきい値（低い方, 高い方）を変えて比べる
img_canny1 = cv2.Canny(img, 10, 100)
img_canny2 = cv2.Canny(img, 80, 200)

cv2.imshow("Canny10-100", img_canny1)
cv2.imshow("Canny80-200", img_canny2)
cv2.waitKey(0)
cv2.destroyAllWindows()
