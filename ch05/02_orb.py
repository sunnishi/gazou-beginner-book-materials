import cv2

img = cv2.imread("src/castle.jpg")
img_g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

orb = cv2.ORB_create()
kp = orb.detect(img_g, None)
print("特徴点の数:", len(kp))

# 特徴点を円で描く（色は点ごとに自動で変わる）
img_orb = cv2.drawKeypoints(img, kp, None)

cv2.imshow("ORB", img_orb)
cv2.waitKey(0)
cv2.destroyAllWindows()
