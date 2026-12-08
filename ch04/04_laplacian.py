import cv2

img = cv2.imread("src/castle.jpg", cv2.IMREAD_GRAYSCALE)

img_lap = cv2.Laplacian(img, cv2.CV_32F)
img_lap = cv2.convertScaleAbs(img_lap)

cv2.imshow("lap", img_lap)
cv2.waitKey(0)
cv2.destroyAllWindows()
