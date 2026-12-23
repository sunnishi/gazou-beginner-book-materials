"""教材を展開したら python check_setup.py で確認。インストールや書き換えはしません。"""
from pathlib import Path
import sys
print("Python", sys.version.split()[0], sys.executable)
print("作業フォルダー", Path.cwd())
if not Path("src").is_dir() or not Path("ch03").is_dir():
    raise SystemExit("src と ch03 の両方が見えるフォルダーに移動してください。")
try:
    import cv2
    import matplotlib
    import numpy
except ImportError as e:
    raise SystemExit(f"{e}\n教材用の環境 gazou で python -m pip install -r requirements.txt を実行してください。")
print("OpenCV", cv2.__version__, "NumPy", numpy.__version__, "matplotlib", matplotlib.__version__)
factory = getattr(cv2, "AKAZE_create", None) or getattr(getattr(cv2, "xfeatures2d", None), "AKAZE_create", None)
if not factory:
    raise SystemExit("AKAZE がありません。新しい環境に opencv-contrib-python を1種類だけ入れてください。")
factory()
for name in ("turtle", "castle", "flower", "dog", "mountain", "leopard", "swan", "blob", "parts"):
    path = Path("src") / (name + ".jpg")
    image = cv2.imread(str(path))
    if image is None:
        raise SystemExit(f"{path} を読めません。ZIPを展開し直し、場所・名前・画像の破損を確認してください。")
    print(path, image.shape)
print("9枚を読み込めました。AKAZE も使用できます。画面表示は別途確認してください。")
