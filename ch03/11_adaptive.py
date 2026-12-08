import cv2

img = cv2.imread("src/flower.jpg", cv2.IMREAD_GRAYSCALE)

# 周りの11×11画素の平均から2を引いた値を、その画素のしきい値にする
img_ada = cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
                                cv2.THRESH_BINARY, 11, 2)

cv2.imshow("ada", img_ada)
cv2.waitKey(0)
cv2.destroyAllWindows()
