import cv2
import numpy as np

img = cv2.imread("src/dog.jpg")

def gamma_correct(img, gamma):
    # 0〜255 の入力に対する出力の表（ルックアップテーブル）を作る
    table = np.zeros((256, 1), dtype=np.uint8)
    for i in range(256):
        table[i][0] = 255 * (i / 255) ** (1.0 / gamma)
    return cv2.LUT(img, table)

img_bright = gamma_correct(img, 1.8)  # 1より大きいと明るくなる
img_dark = gamma_correct(img, 0.4)    # 1より小さいと暗くなる

cv2.imshow("img", img)
cv2.imshow("gamma1.8", img_bright)
cv2.imshow("gamma0.4", img_dark)
cv2.waitKey(0)
cv2.destroyAllWindows()
