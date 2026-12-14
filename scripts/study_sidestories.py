import json
import ssl
import urllib.request
from io import BytesIO
from pathlib import Path
from PIL import Image, ImageDraw

EXCEL = Path(r"D:\AI\Codex\Arknights_mine\server\LocalArknights\LocalArknights_rootlocation\data\excel")
ROOT = Path(r"d:\AI\Codex\Zaqizaba\arknights-astra-film")
REF_DIR = ROOT / "refs" / "operators"
REF_DIR.mkdir(parents=True, exist_ok=True)
ART_BOARD = Path(r"C:\Users\陈化\.gemini\antigravity\brain\af1c9421-d3ab-4dcd-be19-0cea84d4d4f4\arknights_12_cast_ref_board.jpg")

sr = json.loads((EXCEL / "story_review_table.json").read_text(encoding="utf-8"))
targets = ["孤星", "叙拉古人", "愚人号", "长夜临光", "巴别塔", "怀黍离", "将进酒", "覆潮之下", "崔林特尔梅之金"]
print("=== CLASSIC SIDESTORIES ===")
for k, v in sr.items():
    nm = v.get("name", "")
    if any(t in nm for t in targets):
        eps = len(v.get("infoUnlockDatas", []))
        print(f"  {k}: {nm} ({eps} eps)")

chars = json.loads((EXCEL / "character_table.json").read_text(encoding="utf-8"))
words = json.loads((EXCEL / "charword_table.json").read_text(encoding="utf-8")).get("charWords", {})
extra_ops = [
    ("08_texas2", "Texas Omertosa", "缄默德克萨斯", ["char_1028_texas2_2.png"]),
    ("09_skadi2", "Skadi Corrupting Heart", "浊心斯卡蒂", ["char_1012_skadi2_2.png"]),
    ("10_muelsyse", "Muelsyse", "缪尔赛思", ["char_249_mlyss_2.png"]),
    ("11_shu", "Shu", "黍", ["char_2025_shu_2.png"]),
    ("12_virtuosa", "Virtuosa", "塑心", ["char_245_cello_2.png"]),
]

print("\n=== SIDESTORY OPERATOR OFFICIAL LINES ===")
for key, en, cn, _ in extra_ops:
    cids = [cid for cid, ci in chars.items() if ci.get("name") == cn and cid.startswith("char_")]
    if not cids:
        continue
    cid = cids[0]
    lines = [
        (w.get("voiceTitle"), w.get("voiceText", "").replace("\n", " "))
        for w in words.values()
        if w.get("charId") == cid and w.get("voiceTitle") in ("作战中1", "作战中2", "作战中3", "晋升后交谈2")
    ]
    print(f"[{cn}] ({cid}):")
    for vt, txt in lines[:3]:
        print(f"  - {vt}: {txt[:85]}")

# Download the 5 new operator E2 portraits
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
HEADERS = {"User-Agent": "Mozilla/5.0"}
BASE_URLS = [
    "https://raw.githubusercontent.com/Aceship/Arknight-Images/main/characters/",
    "https://raw.githubusercontent.com/Yuanyan3060/ArknightsGameResource/main/char/",
]

for key, en, cn, cands in extra_ops:
    out_path = REF_DIR / f"{key}.jpg"
    if out_path.exists():
        continue
    raw = None
    for base in BASE_URLS:
        for fn in cands:
            try:
                req = urllib.request.Request(base + fn, headers=HEADERS)
                with urllib.request.urlopen(req, timeout=15, context=ctx) as r:
                    raw = r.read()
                    break
            except Exception:
                continue
        if raw:
            break
    if not raw:
        print(f"[MISS ART] {key}")
        continue
    im = Image.open(BytesIO(raw)).convert("RGBA")
    bbox = im.getbbox()
    if bbox:
        im = im.crop(bbox)
    bg = Image.new("RGBA", im.size, (18, 22, 28, 255))
    bg.alpha_composite(im)
    bg.convert("RGB").save(out_path, quality=92)
    print(f"[OK ART] {key} {im.size}")

# Build 4x3 full 12-operator reference board
all_files = sorted(REF_DIR.glob("[0-1][0-9]_*.jpg"))
cols, tw, th, pad = 4, 400, 400, 12
rows = (len(all_files) + cols - 1) // cols
board = Image.new("RGB", (cols * tw + (cols + 1) * pad, rows * th + (rows + 1) * pad + 48), (14, 17, 22))
draw = ImageDraw.Draw(board)
draw.text((pad, 14), f"Arknights 4-Min Epic: Official 12-Operator Reference Board (Mainline + SideStories)", fill=(235, 220, 185))
for i, p in enumerate(all_files):
    r, c = divmod(i, cols)
    x = pad + c * (tw + pad)
    y = 48 + pad + r * (th + pad)
    im = Image.open(p).convert("RGB")
    im.thumbnail((tw, th), Image.Resampling.LANCZOS)
    ox = x + (tw - im.width) // 2
    oy = y + (th - im.height) // 2
    board.paste(im, (ox, oy))
    draw.rectangle([x + 6, y + 6, x + 175, y + 30], fill=(10, 12, 16))
    draw.text((x + 12, y + 12), p.stem, fill=(255, 200, 90))

board.save(ROOT / "refs" / "operator_ref_board_12.jpg", quality=90)
board.save(ART_BOARD, quality=90)
print("Saved 12-operator ref board:", ART_BOARD, f"({len(all_files)} chars)")
