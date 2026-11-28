# __main__.py

import sys
from pathlib import Path

from hydrant_qrcode.core import generate, load_codes


def main() -> int:
    root = Path.cwd()
    source = root / "input.json"

    if not source.exists():
        print(f"未找到 input.json，请把数据文件放到：{source}")
        input("按任意键退出...")
        return 1

    try:
        codes = load_codes(source)
    except Exception as exc:  # noqa: BLE001 - 数据格式错误统一提示
        print(f"input.json 解析失败：{exc}")
        input("按任意键退出...")
        return 1

    if not codes:
        print("input.json 中没有可用的 assetCode")
        input("按任意键退出...")
        return 1

    out_dir = generate(codes, root / "output")
    print(f"已生成 {len(codes)} 张二维码，文件在 {out_dir}（含 清单.txt 对照表）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
