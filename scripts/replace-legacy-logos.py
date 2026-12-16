from pathlib import Path
import urllib.request
import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "مجلد جديد"
OUT = ROOT / "campaign-ready"
OUT.mkdir(exist_ok=True)

POSTERS = [
    ("مسار البوستر 1 copy.jpg", "poster-01-masar-logo.jpg", "white", (0.305, 0.025, 0.655, 0.285)),
    ("بوستر مسار 2 copy.jpg", "poster-02-masar-logo.jpg", "green", (0.285, 0.020, 0.665, 0.300)),
    ("بوستر مسار 3 copy.jpg", "poster-03-masar-logo.jpg", "white", (0.320, 0.025, 0.635, 0.275)),
    ("مسار 4 copy.jpg", "poster-04-masar-logo.jpg", "white", (0.315, 0.020, 0.640, 0.270)),
]
URLS = {
    "white": "https://raw.githubusercontent.com/hamdy20022022-hub/Masar-map/main/logo-white.png",
    "green": "https://raw.githubusercontent.com/hamdy20022022-hub/Masar-map/main/logo-green.png",
}

def get_logo(color):
    path = OUT / f"official-logo-{color}.png"
    if not path.exists():
        urllib.request.urlretrieve(URLS[color], path)
    return Image.open(path).convert("RGBA")

def remove_old_logo(image, box):
    w, h = image.size
    x1, y1, x2, y2 = [int(v * d) for v, d in zip(box, (w, h, w, h))]
    arr = cv2.cvtColor(np.array(image.convert("RGB")), cv2.COLOR_RGB2BGR)
    mask = np.zeros((h, w), np.uint8)
    # Rounded, slightly generous logo zone; the surrounding background is a smooth gradient.
    cv2.rectangle(mask, (x1, y1), (x2, y2), 255, -1)
    repaired = cv2.inpaint(arr, mask, 17, cv2.INPAINT_TELEA)
    return Image.fromarray(cv2.cvtColor(repaired, cv2.COLOR_BGR2RGB))

for source_name, output_name, color, box in POSTERS:
    src = SOURCE / source_name
    if not src.exists():
        raise FileNotFoundError(src)
    original = Image.open(src).convert("RGB")
    cleaned = remove_old_logo(original, box).convert("RGBA")
    logo = get_logo(color)
    # Keep the original logo's visual footprint and preserve its native aspect ratio.
    target_w = int(original.width * 0.30)
    target_h = int(original.height * 0.18)
    logo.thumbnail((target_w, target_h), Image.Resampling.LANCZOS)
    x = (original.width - logo.width) // 2
    y = int(original.height * 0.045)
    cleaned.alpha_composite(logo, (x, y))
    cleaned.convert("RGB").save(OUT / output_name, quality=94, optimize=True)
    print(f"Created {OUT / output_name}")
