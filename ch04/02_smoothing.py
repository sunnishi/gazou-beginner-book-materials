import cv2

img = cv2.imread("src/leopard.jpg")

img_blur = cv2.blur(img, (9, 9))              # 平均化
img_ga = cv2.GaussianBlur(img, (9, 9), 2)     # ガウシアン
img_me = cv2.medianBlur(img, 9)               # メディアン
img_bi = cv2.bilateralFilter(img, 9, 75, 75)  # バイラテラル

cv2.imshow("blur", img_blur)
cv2.imshow("gaussian", img_ga)
cv2.imshow("median", img_me)
cv2.imshow("bilateral", img_bi)
cv2.waitKey(0)
cv2.destroyAllWindows()
