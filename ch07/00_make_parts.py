import os
import cv2
import numpy as np

# 白い紙に黒い丸い部品を並べ、真上から撮った写真のまねをする
# 1mm = 8画素。部品は（横mm, 縦mm, 直径mm）で指定する
SCALE = 8
parts = [(22, 24, 20), (55, 24, 20), (90, 26, 24), (125, 25, 16),
         (24, 62, 24), (62, 68, 30), (100, 62, 20), (128, 66, 16)]

img = np.full((900, 1200), 205, dtype=np.uint8)
for x, y, d in parts:
    cv2.circle(img, (x * SCALE, y * SCALE), d * SCALE // 2, 75, -1,
               cv2.LINE_AA)

# 小さなごみを三つ置く
for x, y in [(330, 420), (640, 330), (1040, 760)]:
    cv2.circle(img, (x, y), 6, 90, -1)

# 右へ行くほど暗くし、少しざらつきを加える
shade = np.linspace(1.0, 0.35, img.shape[1])[None, :]
rng = np.random.default_rng(0)
img = img * shade + rng.normal(0, 3, img.shape)
img = np.clip(img, 0, 255).astype(np.uint8)

os.makedirs("src", exist_ok=True)
if not cv2.imwrite("src/parts.jpg", img):
    raise OSError("src/parts.jpg を保存できません")
print("src/parts.jpg を作りました")
