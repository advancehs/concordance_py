# concordance_py

`concordance_py` 是对原始 R 包 [`advancehs/concordance`](https://github.com/advancehs/concordance) 的 Python 端口。

## 安装

```bash
pip install .
```

## 主要函数

- `concord`
- `get_desc`
- `get_product`
- `get_intermediate`
- `get_proddiff`
- `get_sigma`
- `get_upstream`

## 用法

```python
from concordance_py import concord, get_desc

get_desc(["120600", "854690"], origin="HS5")
concord(["120600", "854690"], origin="HS", destination="NAICS", dest_digit=6)
```

## 说明

- 参数命名改成了 Python 风格，例如 `dest_digit`、`all_matches`、`ignore_case`。
- 数据来自原始 R 包 `data/` 目录，并已转换为 Parquet 随包分发。

## 详细使用说明

见 [USAGE.md](USAGE.md)。
