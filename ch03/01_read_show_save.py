import os
import cv2

# 画像を読み込む（読めないときは None が返る）
img = cv2.imread("src/turtle.jpg")
if img is None:
    raise FileNotFoundError("src/turtle.jpg が見つかりません")

# 画像を表示する（何かキーを押すとウィンドウが閉じる）
cv2.imshow("img", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

# output フォルダーを作り、画像を保存する
os.makedirs("output", exist_ok=True)
if not cv2.imwrite("output/turtle_copy.jpg", img):
    raise OSError("画像を保存できません")
