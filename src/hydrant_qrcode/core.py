# core.py

import io
import json
import shutil
from pathlib import Path

import qrcode
from PIL import Image, ImageDraw, ImageFont

TARGET = 512
BAND = 64


def load_codes(path: Path) -> list:
    """返回 [(原序号, assetCode), ...]，assetCode 为空的记录跳过但保留原序号。"""
    records = json.loads(Path(path).read_text(encoding="utf-8"))["data"]["records"]
    codes = []
    for index, record in enumerate(records, 1):
        code = str(record.get("assetCode") or "").strip()
        if code:
            codes.append((index, code))
    return codes


def generate(codes, out_dir: Path) -> Path:
    """清空 out_dir 后按原序号生成 N.png，并写一份文件名对照清单。"""
    out_dir = Path(out_dir)
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)

    lines = []
    for index, code in codes:
        _save(code, out_dir / f"{index}.png")
        lines.append(f"{index}.png\t{code}")
    (out_dir / "清单.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out_dir


def _save(code: str, target: Path) -> None:
    qr = qrcode.QRCode(border=4)
    qr.add_data(code)
    qr.make(fit=True)
    box = max(1, TARGET // (qr.modules_count + 8))
    qr.box_size = box
    buffer = io.BytesIO()
    qr.make_image(fill_color="black", back_color="white").save(buffer)
    buffer.seek(0)
    qr_img = Image.open(buffer).convert("RGB")

    canvas = Image.new("RGB", (qr_img.width, qr_img.height + BAND), "white")
    canvas.paste(qr_img, (0, 0))
    draw = ImageDraw.Draw(canvas)
    font = _font()
    left, top, right, bottom = draw.textbbox((0, 0), code, font=font)
    draw.text(
        ((canvas.width - (right - left)) / 2 - left,
         qr_img.height + (BAND - (bottom - top)) / 2 - top),
        code,
        fill="black",
        font=font,
    )
    canvas.save(target, "PNG")


def _font():
    for name in ("arial.ttf", "C:/Windows/Fonts/arial.ttf", "DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(name, 40)
        except OSError:
            continue
    return ImageFont.load_default()
