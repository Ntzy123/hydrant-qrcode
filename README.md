# hydrant-qrcode

按工单列表批量生成消火栓资产二维码。

## 用法

1. 把接口返回的 JSON 保存到项目根目录，命名为 `input.json`（结构参考 `docs/1042.json`）。
2. 生成二维码：

```bash
make setup   # 首次：创建 .venv 并安装依赖
make run
```

3. 结果在 `output/` 下：`1.png`、`2.png`……按 `data.records` 原顺序编号，
   另有 `清单.txt` 记录「文件名 → assetCode」对照。

`assetCode` 为空的记录跳过，编号保留原位置（出现空号）。
每次运行会先清空 `output/` 再生成。

缺少 `input.json` 时会打印提示，按任意键退出。
