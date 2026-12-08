import cv2

img = cv2.imread("src/castle.jpg")
img_g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# OpenCV 4 は cv2.AKAZE_create()
# OpenCV 5 は cv2.xfeatures2d.AKAZE_create()
# （OpenCV 5 では opencv-contrib-python が必要）
if hasattr(cv2, "AKAZE_create"):
    akaze = cv2.AKAZE_create()
else:
    akaze = cv2.xfeatures2d.AKAZE_create()
kp = akaze.detect(img_g, None)
print("特徴点の数:", len(kp))

img_akaze = cv2.drawKeypoints(img, kp, None)

cv2.imshow("AKAZE", img_akaze)
cv2.waitKey(0)
cv2.destroyAllWindows()
