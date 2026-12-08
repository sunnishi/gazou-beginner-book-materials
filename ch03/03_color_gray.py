import cv2

img = cv2.imread("src/turtle.jpg")
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
img_hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

print(img.shape)       # カラー：色の数は3
print(img_gray.shape)  # グレースケール：色の数がない
print(img_hsv.shape)   # HSV：色相・彩度・明度の3つ

# 1画素の値を見る（OpenCVのカラーは B, G, R の順）
print(img[100, 200])
print(img_gray[100, 200])

cv2.imshow("img", img)
cv2.imshow("gray", img_gray)
cv2.waitKey(0)
cv2.destroyAllWindows()
