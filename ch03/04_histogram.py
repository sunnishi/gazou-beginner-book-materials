import cv2
import matplotlib.pyplot as plt

img = cv2.imread("src/dog.jpg")

# カラーのヒストグラム（B, G, R の順に描く）
color_list = ["blue", "green", "red"]
for i, color in enumerate(color_list):
    hist = cv2.calcHist([img], [i], None, [256], [0, 256])
    plt.plot(hist, color=color)
plt.xlim(0, 255)
plt.show()

# グレースケールのヒストグラム
img_gray = cv2.imread("src/dog.jpg", cv2.IMREAD_GRAYSCALE)
hist2 = cv2.calcHist([img_gray], [0], None, [256], [0, 256])
plt.plot(hist2, color="black")
plt.xlim(0, 255)
plt.show()
