import cv2

img = cv2.imread("src/flower.jpg", cv2.IMREAD_GRAYSCALE)

# しきい値50で2値化（50より大きい画素を白、それ以外を黒にする）
threshold = 50
ret, img_th = cv2.threshold(img, threshold, 255, cv2.THRESH_BINARY)

cv2.imshow("img", img)
cv2.imshow("img_th", img_th)
cv2.waitKey(0)
cv2.destroyAllWindows()
