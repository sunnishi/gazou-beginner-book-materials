import cv2

img = cv2.imread("src/swan.jpg")
h, w = img.shape[:2]

# 画像の中心を軸に、反時計回りに30度回す（倍率は1）
rot_mat = cv2.getRotationMatrix2D((w / 2, h / 2), 30, 1)
img_rot = cv2.warpAffine(img, rot_mat, (w, h))

cv2.imshow("rotation", img_rot)
cv2.waitKey(0)
cv2.destroyAllWindows()
