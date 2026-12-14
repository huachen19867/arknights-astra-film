import ssl
import urllib.request
from io import BytesIO
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(r"d:\AI\Codex\Zaqizaba\arknights-astra-film")
REF_DIR = ROOT / "refs" / "operators"
REF_DIR.mkdir(parents=True, exist_ok=True)
ART_BOARD = Path(r"C:\Users\陈化\.gemini\antigravity\brain\af1c9421-d3ab-4dcd-be19-0cea84d4d4f4\arknights_operator_ref_board.jpg")

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
HEADERS = {"User-Agent": "Mozilla/5.0"}

BASE_URLS = [
    "https://raw.githubusercontent.com/Yuanyan3060/ArknightsGameResource/main/char/",
    "https://raw.githubusercontent.com/Aceship/Arknight-Images/main/characters/",
]

# (key, label, candidate filenames)
OPERATORS = [
    ("01_amiya", "Amiya (Guard)", ["char_1001_amiya2_2.png", "char_002_amiya_2.png"]),
    ("02_chen", "Ch'en", ["char_010_chen_2.png"]),
    ("03_mlynar", "Mlynar", ["char_4064_mlynar_2.png"]),
    ("04_nearl2", "Nearl Radiant", ["char_1014_nearl2_2.png"]),
    ("05_kaltsit", "Kal'tsit", ["char_003_kalts_2.png"]),
    ("06_logos", "Logos", ["char_4133_logos_2.png"]),
    ("07_wisadel", "Wis'adel", ["char_1035_wisdel_2.png"]),
]


def fetch_first(candidates):
    for base in BASE_URLS:
        for fn in candidates:
            url = base + fn
            try:
                req = urllib.request.Request(url, headers=HEADERS)
                with urllib.request.urlopen(req, timeout=15, context=ctx) as r:
                    return r.read(), url
            except Exception:
                continue
    return None, None


def main():
    saved = []
    for key, label, cands in OPERATORS:
        raw, url = fetch_first(cands)
        if not raw:
            print(f"[MISS] {key}")
            continue
        im = Image.open(BytesIO(raw)).convert("RGBA")
        # Crop transparent margins so character fills reference tile cleanly
        bbox = im.getbbox()
        if bbox:
            im = im.crop(bbox)
        bg = Image.new("RGBA", im.size, (18, 22, 28, 255))
        bg.alpha_composite(im)
        out_path = REF_DIR / f"{key}.jpg"
        bg.convert("RGB").save(out_path, quality=92)
        saved.append((key, label, out_path))
        print(f"[OK] {key} {im.size} <- {url}")

    if not saved:
        return

    cols, tw, th, pad = 4, 420, 420, 14
    rows = (len(saved) + cols - 1) // cols
    board = Image.new("RGB", (cols * tw + (cols + 1) * pad, rows * th + (rows + 1) * pad + 48), (14, 17, 22))
    draw = ImageDraw.Draw(board)
    draw.text((pad, 14), f"Arknights Official E2 Operator Reference Board ({len(saved)} Cast Members)", fill=(235, 220, 185))

    for i, (key, label, p) in enumerate(saved):
        r, c = divmod(i, cols)
        x = pad + c * (tw + pad)
        y = 48 + pad + r * (th + pad)
        im = Image.open(p).convert("RGB")
        im.thumbnail((tw, th), Image.Resampling.LANCZOS)
        ox = x + (tw - im.width) // 2
        oy = y + (th - im.height) // 2
        board.paste(im, (ox, oy))
        draw.rectangle([x + 6, y + 6, x + 200, y + 32], fill=(10, 12, 16))
        draw.text((x + 12, y + 12), f"{key} · {label}", fill=(255, 200, 90))

    board.save(ROOT / "refs" / "operator_ref_board.jpg", quality=90)
    board.save(ART_BOARD, quality=90)
    print("Saved reference board:", ART_BOARD)


if __name__ == "__main__":
    main()
