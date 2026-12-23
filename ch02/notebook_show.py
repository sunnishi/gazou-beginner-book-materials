import cv2
import matplotlib.pyplot as plt


def show(title, img):
    """画像をセルの下に表示する"""
    if img.ndim == 3:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)  # 色の順を直す
    plt.imshow(img, cmap="gray", vmin=0, vmax=255)
    plt.title(title)
    plt.axis("off")
    plt.show()


# 本書のコードの表示を、上の show に置き換える
cv2.imshow = show
cv2.waitKey = lambda delay=0: -1
cv2.destroyAllWindows = lambda: None
