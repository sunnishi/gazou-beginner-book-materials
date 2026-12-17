import os
import cv2
import numpy as np

# 第5章・第6章で使う練習用の画像（src/blob.jpg）を作る
img = np.zeros((640, 640, 3), dtype=np.uint8)
img[:] = (40, 25, 10)                      # 背景は暗い紺色（B, G, R）

cv2.ellipse(img, (110, 110), (75, 55), 15, 0, 360,
            (200, 170, 90), -1)
cv2.ellipse(img, (320, 115), (50, 85), -30, 0, 360,
            (150, 190, 220), -1)
cv2.circle(img, (530, 110), 62, (170, 120, 80), -1)
cv2.circle(img, (110, 320), 78, (110, 90, 70), -1)
pts = np.array([[250, 270], [340, 250], [400, 300],
                [370, 380], [280, 390], [240, 330]], np.int32)
cv2.fillPoly(img, [pts], (130, 150, 90))
cv2.ellipse(img, (500, 330), (30, 95), 0, 0, 360,
            (190, 110, 60), -1)
cv2.ellipse(img, (590, 330), (28, 80), 8, 0, 360,
            (150, 160, 210), -1)
cv2.ellipse(img, (115, 540), (85, 70), 0, 180, 360,
            (170, 100, 70), -1)
cv2.rectangle(img, (230, 480), (390, 600), (120, 90, 150), -1)
cv2.ellipse(img, (530, 580), (85, 85), 0, 180, 360,
            (210, 160, 170), -1)

os.makedirs("src", exist_ok=True)
if not cv2.imwrite("src/blob.jpg", img):
    raise OSError("src/blob.jpg を保存できません")
print("src/blob.jpg を作りました")
