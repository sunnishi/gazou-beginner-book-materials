import cv2

img = cv2.imread("src/castle.jpg", cv2.IMREAD_GRAYSCALE)

# x方向（横の変化）とy方向（縦の変化）のSobelフィルタ
img_sobelx = cv2.Sobel(img, cv2.CV_32F, 1, 0, ksize=3)
img_sobely = cv2.Sobel(img, cv2.CV_32F, 0, 1, ksize=3)

# マイナスの値を含むので、絶対値を取って0〜255に収めてから表示する
img_sobelx = cv2.convertScaleAbs(img_sobelx)
img_sobely = cv2.convertScaleAbs(img_sobely)

cv2.imshow("x", img_sobelx)
cv2.imshow("y", img_sobely)
cv2.waitKey(0)
cv2.destroyAllWindows()
