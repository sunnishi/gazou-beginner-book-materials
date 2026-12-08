import cv2

img = cv2.imread("src/castle.jpg", cv2.IMREAD_GRAYSCALE)

# 先にガウシアンブラーで細かいノイズをならし、
# それからラプラシアンをかける
img_blur = cv2.GaussianBlur(img, (5, 5), 2)
img_lap2 = cv2.Laplacian(img_blur, cv2.CV_32F)
# ぼかした分だけ値が小さくなるので、4倍して見やすくする
img_lap2 = cv2.convertScaleAbs(img_lap2, alpha=4)

cv2.imshow("lap2", img_lap2)
cv2.waitKey(0)
cv2.destroyAllWindows()
