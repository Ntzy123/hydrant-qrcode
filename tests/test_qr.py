# test_qr.py

import json

from hydrant_qrcode.core import generate, load_codes


def test_generate_keeps_original_index(tmp_path):
    data = {"data": {"records": [
        {"assetCode": "122057088"},
        {"assetCode": None},
        {"assetCode": "123445822"},
    ]}}
    source = tmp_path / "input.json"
    source.write_text(json.dumps(data), encoding="utf-8")

    codes = load_codes(source)
    assert codes == [(1, "122057088"), (3, "123445822")]

    out_dir = tmp_path / "output"
    out_dir.mkdir()
    (out_dir / "stale.png").write_bytes(b"old")

    generate(codes, out_dir)
    assert (out_dir / "1.png").exists()
    assert (out_dir / "3.png").exists()
    assert not (out_dir / "2.png").exists()
    assert not (out_dir / "stale.png").exists()
    assert "3.png\t123445822" in (out_dir / "清单.txt").read_text(encoding="utf-8")
