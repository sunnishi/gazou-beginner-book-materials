import cv2

img = cv2.imread("src/turtle.jpg")
print(img.shape)          # (高さ, 幅, 色の数)

# 幅300・高さ300にする（指定は (幅, 高さ) の順）
img_resize = cv2.resize(img, (300, 300))
print(img_resize.shape)

# 縦横の比を保って半分にする
img_half = cv2.resize(img, None, fx=0.5, fy=0.5)
print(img_half.shape)

cv2.imshow("img", img)
cv2.imshow("resize", img_resize)
cv2.imshow("half", img_half)
cv2.waitKey(0)
cv2.destroyAllWindows()
