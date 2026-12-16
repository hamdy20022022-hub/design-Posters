from pathlib import Path
import urllib.request
import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "مجلد جديد"
OUT = ROOT / "campaign-ready"
OUT.mkdir(exist_ok=True)

# Source originals remain untouched. Coordinates are normalized to each poster.
POSTERS = [
    ("مسار البوستر 1 copy.jpg", "poster-01-masar-logo.jpg", "white"),
    ("بوستر مسار 2 copy.jpg", "poster-02-masar-logo.jpg", "green"),
    ("بوستر مسار 3 copy.jpg", "poster-03-masar-logo.jpg", "white"),
    ("مسار 4 copy.jpg", "poster-04-masar-logo.jpg", "white"),
]
URLS = {
    "white": "https://raw.githubusercontent.com/hamdy20022022-hub/Masar-map/main/logo-white.png",
    "green": "https://raw.githubusercontent.com/hamdy20022022-hub/Masar-map/main/logo-green.png",
}
# Tight crop around the legacy wordmark only, excluding the rest of each layout.
ROI = (0.285, 0.025, 0.715, 0.295)

def get_logo(color):
    path = OUT / f"official-logo-{color}.png"
    if not path.exists() or path.stat().st_size < 1000:
        urllib.request.urlretrieve(URLS[color], path)
    logo = Image.open(path).convert("RGBA")
    if logo.getbbox() is None:
        raise RuntimeError(f"Official {color} logo is empty")
    return logo

def legacy_logo_mask(image, color):
    rgb = np.asarray(image.convert("RGB"))
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
    h, w = rgb.shape[:2]
    x1, y1, x2, y2 = [int(v * d) for v, d in zip(ROI, (w, h, w, h))]
    roi = hsv[y1:y2, x1:x2]
    hue, sat, val = cv2.split(roi)
    if color == "white":
        # White Arabic wordmark on the green posters.
        mask_roi = ((sat < 75) & (val > 165)).astype(np.uint8) * 255
    else:
        # Green wordmark plus the small gold tagline on the pale poster.
        green = (sat > 75) & (hue >= 30) & (hue <= 105) & (val < 225)
        gold = (sat > 85) & (hue >= 12) & (hue < 38) & (val > 90)
        mask_roi = (green | gold).astype(np.uint8) * 255
    # Include anti-aliased edge pixels, but never paint over the entire logo panel.
    kernel = np.ones((3, 3), np.uint8)
    mask_roi = cv2.dilate(mask_roi, kernel, iterations=1)
    mask = np.zeros((h, w), dtype=np.uint8)
    mask[y1:y2, x1:x2] = mask_roi
    area = int(np.count_nonzero(mask))
    roi_area = (x2 - x1) * (y2 - y1)
    if area < 500 or area > roi_area * 0.30:
        raise RuntimeError(f"Legacy logo mask looks unsafe: {area} pixels in {image.size}")
    return mask

def clean_legacy_logo(image, color):
    mask = legacy_logo_mask(image, color)
    arr = cv2.cvtColor(np.asarray(image.convert("RGB")), cv2.COLOR_RGB2BGR)
    # Inpaint only the old logo strokes, preserving the original gradient/background.
    repaired = cv2.inpaint(arr, mask, 9, cv2.INPAINT_TELEA)
    return Image.fromarray(cv2.cvtColor(repaired, cv2.COLOR_BGR2RGB))

for source_name, output_name, color in POSTERS:
    src = SOURCE / source_name
    if not src.is_file():
        raise FileNotFoundError(f"Missing original poster: {src}")
    original = Image.open(src).convert("RGB")
    cleaned = clean_legacy_logo(original, color).convert("RGBA")
    logo = get_logo(color)

    # New official logo: preserve aspect ratio and keep it within the old top-center zone.
    max_w = int(original.width * 0.34)
    max_h = int(original.height * 0.215)
    logo.thumbnail((max_w, max_h), Image.Resampling.LANCZOS)
    x = (original.width - logo.width) // 2
    y = int(original.height * 0.045)
    cleaned.alpha_composite(logo, (x, y))

    target = OUT / output_name
    cleaned.convert("RGB").save(target, quality=96, subsampling=0, optimize=True)
    # Verify output is readable and dimensions match the source.
    with Image.open(target) as check:
        if check.size != original.size or check.format != "JPEG":
            raise RuntimeError(f"Output verification failed: {target}")
    print(f"OK {output_name}: {original.width}x{original.height}")
