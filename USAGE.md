# concordance_py 使用说明

`concordance_py` 是对 R 包 `concordance` 的 Python 端口，用于在国际贸易和产业研究中常见的分类体系之间做代码转换，并提供描述、关键词检索、Rauch 产品差异化、贸易弹性、产业上下游程度等查询工具。

## 1. 安装与导入

### 从 GitHub 直接安装

```bash
pip install "git+https://github.com/advancehs/concordance_py.git"
```

### 克隆后本地开发安装

```bash
git clone https://github.com/advancehs/concordance_py.git
cd concordance_py
pip install -e .
```

### 导入

```python
from concordance_py import concord, get_desc
```

Python 要求：`>=3.10`

---

## 2. 支持的分类体系

- **HS**：`HS0`、`HS1`、`HS2`、`HS3`、`HS4`、`HS5`、`HS6`、`HS`
- **SITC**：`SITC1`、`SITC2`、`SITC3`、`SITC4`
- **NAICS**：`NAICS2002`、`NAICS2007`、`NAICS2012`、`NAICS2017`、`NAICS`
- **ISIC**：`ISIC2`、`ISIC3`、`ISIC3.1`、`ISIC4`
- **BEC**：`BEC4`

建议：**跨体系转换时尽量使用明确版本**，例如 `HS5`、`NAICS2017`、`ISIC4`，这样结果最稳定、也最容易解释。

---

## 3. 输入输出规则

### 输入

大多数函数的 `sourcevar` 都接受：

- 单个字符串，例如 `"120600"`
- 字符串列表，例如 `["120600", "854690"]`

### 输出

- 输入是**单个字符串**时，通常返回**单个结果**
- 输入是**列表**时，通常返回**等长列表**
- `concord(..., all_matches=True)` 返回：
  - 单个输入时：`{"match": [...], "weight": [...]}`
  - 多个输入时：由上述字典组成的列表

### 代码格式要求

1. **HS / SITC / ISIC / NAICS**：同一批输入必须位数一致。
2. **HS 代码请保留前导 0**。例如用 `"010110"`，不要写成 `"10110"`。
3. **BEC4 不要左侧补 0**；应使用原始代码，必要时补尾部 0。
4. 对于大表，导入数据时请把代码列读成字符串。

例如：

```python
import pandas as pd

df = pd.read_csv("trade.csv", dtype={"hs6": "string"})
```

---

## 4. 函数总览

### 4.1 核心转换函数

#### `concord(sourcevar, origin, destination, dest_digit=4, all_matches=False)`

通用转换入口。你大多数时候只需要记住这一个函数。

```python
from concordance_py import concord

concord(["120600", "854690"], origin="HS", destination="NAICS", dest_digit=6)
# ['111120', '326199']
```

如果你想保留所有匹配及权重：

```python
concord(["120600", "854690"], origin="HS", destination="NAICS", dest_digit=6, all_matches=True)
# [
#   {'match': ['111120'], 'weight': [1.0]},
#   {'match': ['326199', '335932'], 'weight': [0.5, 0.5]}
# ]
```

### 4.2 `concord*` 包装函数

下面这些函数都是 `concord()` 的薄封装，主要作用是让调用意图更明确；参数与返回格式和 `concord()` 一致。

| 函数 | 典型用途 | 默认 `dest_digit` | 例子 |
|---|---|---:|---|
| `concord_hs` | HS 内部版本转换 | 4 | `concord_hs(["120600"], origin="HS5", destination="HS3", dest_digit=6)` |
| `concord_sitc` | SITC 内部版本转换 | 4 | `concord_sitc(["22240"], origin="SITC4", destination="SITC2", dest_digit=5)` |
| `concord_naics` | NAICS 内部版本转换 | 4 | `concord_naics(["111120"], origin="NAICS2017", destination="NAICS2007", dest_digit=6)` |
| `concord_isic` | ISIC 内部版本转换 | 4 | `concord_isic(["1549"], origin="ISIC3.1", destination="ISIC4", dest_digit=4)` |
| `concord_hs_naics` | HS ↔ NAICS | 6 | `concord_hs_naics(["120600"], origin="HS", destination="NAICS", dest_digit=6)` |
| `concord_hs_sitc` | HS ↔ SITC | 4 | `concord_hs_sitc(["120600"], origin="HS", destination="SITC4", dest_digit=5)` |
| `concord_hs_isic` | HS ↔ ISIC | 4 | `concord_hs_isic(["120600"], origin="HS", destination="ISIC3", dest_digit=4)` |
| `concord_sitc_naics` | SITC ↔ NAICS | 6 | `concord_sitc_naics(["22240"], origin="SITC4", destination="NAICS", dest_digit=6)` |
| `concord_sitc_isic` | SITC ↔ ISIC | 4 | `concord_sitc_isic(["22240"], origin="SITC4", destination="ISIC3", dest_digit=4)` |
| `concord_naics_isic` | NAICS ↔ ISIC | 4 | `concord_naics_isic(["111120"], origin="NAICS2017", destination="ISIC4", dest_digit=4)` |
| `concord_hs_bec` | HS ↔ BEC4 | 2 | `concord_hs_bec(["120600"], origin="HS", destination="BEC4", dest_digit=2)` |
| `concord_sitc_bec` | SITC ↔ BEC4 | 2 | `concord_sitc_bec(["22240"], origin="SITC4", destination="BEC4", dest_digit=2)` |
| `concord_naics_bec` | NAICS ↔ BEC4 | 2 | `concord_naics_bec(["111120"], origin="NAICS", destination="BEC4", dest_digit=2)` |
| `concord_isic_bec` | ISIC ↔ BEC4 | 2 | `concord_isic_bec(["0111"], origin="ISIC4", destination="BEC4", dest_digit=2)` |

说明：

- `all_matches=False` 时返回“模式匹配”（权重最高的匹配；若并列则取第一个）
- `all_matches=True` 时返回全部匹配和对应权重，适合需要自己做加权分配的场景
- BEC4 最多支持 3 位；如果请求更细位数，函数会自动回退并给出 warning

---

## 5. 查询与指标函数

### 5.1 `get_desc(sourcevar, origin)`

返回代码描述。

```python
from concordance_py import get_desc

get_desc(["120600", "854690"], origin="HS5")
# [
#   'Oil seeds; sunflower seeds, whether or not broken',
#   'Electrical insulators; other than of glass and ceramics'
# ]
```

不同位数也可以：

```python
get_desc(["1206", "8546"], origin="HS5")
get_desc(["12", "85"], origin="HS5")
```

注意：

- `get_desc` 支持版本化 NAICS（如 `NAICS2017`），**不支持合并版 `NAICS`**
- `ISIC3.1` 支持 `get_desc`

---

### 5.2 `get_product(pattern, origin, digits=4, type="regex", ignore_case=True)`

按描述关键词反查代码。

```python
from concordance_py import get_product

manu_codes = get_product(
    pattern="manu",
    origin="NAICS2017",
    digits=4,
    type="regex",
    ignore_case=True,
)

manu_codes[:10]
# ['3111', '3113', '3114', '3115', '3118', '3119', '3121', '3122', '3152', '3159']
```

配合 `get_desc()` 使用：

```python
get_desc(manu_codes[:5], origin="NAICS2017")
```

参数说明：

- `type="regex"`：正则匹配
- `type="fixed"`：字面匹配
- `type="coll"`：当前 Python 端口中按字面匹配处理

注意：

- 无匹配时返回 `None`，并给出 warning
- `get_product` **不支持 `NAICS` 合并版**
- `get_product` **不支持 `ISIC3.1`**

---

### 5.3 `get_intermediate(sourcevar, origin)`

按描述中的关键词（`part`、`intermediate`、`component`）计算“中间品/零部件倾向”的比例。

```python
from concordance_py import get_intermediate

get_intermediate(["11", "31-33", "42"], origin="NAICS2017")
# [0.0, 0.044444444444444446, 0.04225352112676056]
```

含义：对每个输入代码，函数先在最细粒度描述数据里识别“中间品相关”条目，再计算其在该类中的占比。

再看一个 HS 例子：

```python
get_intermediate(["03", "84"], origin="HS5")
```

注意：

- 对 NAICS，推荐使用版本化分类，如 `NAICS2017`
- `get_intermediate` **不支持 `NAICS` 合并版**
- `get_intermediate` **不支持 `ISIC3.1`**
- 对很宽泛的大类（特别是 BEC4）解释时要谨慎

---

### 5.4 `get_proddiff(sourcevar, origin, setting="CON", prop="")`

返回 Rauch 产品差异化分类。底层将输入 concord 到 `SITC2` 4 位，再计算：

- `w`：同质品 / organized exchange
- `r`：reference priced
- `n`：differentiated goods

#### 返回完整汇总表

```python
from concordance_py import get_proddiff

out = get_proddiff(["22240", "04110"], origin="SITC2", setting="CON")
out[0]
#   rauch  freq  proportion
# 0     w     0         0.0
# 1     r     1         1.0
# 2     n     0         0.0
```

#### 只返回某一类的占比

```python
get_proddiff(["22240", "04110"], origin="SITC2", setting="CON", prop="r")
# [1.0, 0.0]
```

#### 跨体系输入也可以

```python
get_proddiff(["1206", "1001", "8546"], origin="HS", setting="CON")
get_proddiff(["111120", "326199"], origin="NAICS", setting="CON", prop="n")
```

说明：

- `setting` 可选 `"CON"`（保守）或 `"LIB"`（宽松）
- `prop` 可选 `"w"`、`"r"`、`"n"`
- `prop=""` 时返回每个输入对应的 `pandas.DataFrame`

---

### 5.5 `get_sigma(sourcevar, origin, country="USA", use_sitc=False, give_avg=True)`

返回 Broda & Weinstein (2006) 的进口需求价格弹性。

#### 标准方式：通过 HS0 三位获取

```python
from concordance_py import get_sigma

get_sigma(
    ["21170", "69978", "21170"],
    origin="SITC4",
    country="KOR",
    use_sitc=False,
    give_avg=True,
)
# [4.5341572761535645, 31.890485763549805, 4.5341572761535645]
```

#### 返回全部匹配的弹性，而不是平均值

```python
get_sigma(
    ["0101", "0207"],
    origin="HS5",
    country="USA",
    use_sitc=True,
    give_avg=False,
)
# [{'elasticity': [2.3072987]}, {'elasticity': [2.9741537]}]
```

说明：

- `use_sitc=False`：默认方式，经 `HS0` 3 位取值
- `use_sitc=True`：只对 `USA` 可用，经 `SITC3` 5 位取值
- `give_avg=True`：多个匹配时返回平均值
- `give_avg=False`：返回完整弹性列表

---

### 5.6 `get_upstream(sourcevar, origin, country, year, setting="GVC_Ui", detailed=False)`

返回产业 upstreamness / downstreamness 指标。

#### 标准指标（Antràs and Chor 2018）

```python
from concordance_py import get_upstream

get_upstream(
    ["01", "29", "80"],
    origin="ISIC3",
    country="USA",
    year=2011,
    setting="GVC_Ui",
    detailed=False,
)
# [2.595109224319458, 1.7952845096588135, 1.0970840454101562]
```

#### 详细美国行业指标（仅 USA，2002/2007/2012）

```python
get_upstream(
    ["111120", "326199"],
    origin="NAICS2012",
    country="USA",
    year=2012,
    detailed=True,
)
# [4.545966002908244, 2.546115869692585]
```

`setting` 可选：

- `"GVC_Ui"`：上游度
- `"GVC_FUGOi"`
- `"GVC_Di"`：下游度
- `"GVC_VAGOi"`

限制：

- `detailed=False` 时：`year` 只能是 **1995–2011**
- `detailed=True` 时：
  - 只能 `country="USA"`
  - 只能 `year in {2002, 2007, 2012}`
  - 只能 `setting="GVC_Ui"`

---

## 6. 大批量 DataFrame 场景怎么用

这是最重要的实务部分。

### 原则 1：**不要逐行调用函数**

不推荐：

```python
# 慢：每一行都重新调用一次 concord
# df["naics6"] = df["hs6"].apply(lambda x: concord(x, origin="HS5", destination="NAICS2017", dest_digit=6))
```

推荐：**先去重，再批量转换，再映射回原表**。

---

### 6.1 一对一输出：最推荐的写法

适用于：

- `concord(..., all_matches=False)`
- `get_desc`
- `get_intermediate`
- `get_sigma(..., give_avg=True)`
- `get_upstream`
- `get_proddiff(..., prop="r")` / `prop="w"` / `prop="n"`

```python
import pandas as pd
from concordance_py import concord

# 1) 读入时就保留字符串格式
trade = pd.read_csv("trade.csv", dtype={"hs6": "string"})

# 2) 清洗并保留前导 0
trade["hs6"] = trade["hs6"].str.zfill(6)

# 3) 只对唯一代码做一次转换
unique_hs = trade["hs6"].dropna().drop_duplicates().tolist()
unique_naics = concord(
    unique_hs,
    origin="HS5",
    destination="NAICS2017",
    dest_digit=6,
    all_matches=False,
)
lookup = dict(zip(unique_hs, unique_naics))

# 4) 映射回整张表
trade["naics6"] = trade["hs6"].map(lookup)
```

优点：

- 重复代码只转换一次
- 速度明显快于逐行 `apply`
- 逻辑最清楚

---

### 6.2 一对多输出：先生成长表，再 merge

适用于：

- `concord(..., all_matches=True)`
- `get_sigma(..., give_avg=False)`
- `get_proddiff(..., prop="")`

例：保留 HS → NAICS 的全部匹配及权重。

```python
import pandas as pd
from concordance_py import concord

trade = pd.read_csv("trade.csv", dtype={"hs6": "string"})
trade["hs6"] = trade["hs6"].str.zfill(6)

unique_hs = trade["hs6"].dropna().drop_duplicates().tolist()
all_matches = concord(
    unique_hs,
    origin="HS5",
    destination="NAICS2017",
    dest_digit=6,
    all_matches=True,
)

rows = []
for hs_code, result in zip(unique_hs, all_matches):
    for naics_code, weight in zip(result["match"], result["weight"]):
        rows.append({
            "hs6": hs_code,
            "naics6": naics_code,
            "weight": weight,
        })

match_df = pd.DataFrame(rows)
trade_long = trade.merge(match_df, on="hs6", how="left")
```

这个 `trade_long` 就是可直接拿去做加权分配、份额分摊、explode 分析的长表。

---

### 6.3 混合位数时，先分组再调用

这个库要求**同一次调用里的代码位数一致**。如果你的表里同时有 2 位、4 位、6 位代码，不要混着一次传入。

```python
import pandas as pd
from concordance_py import get_desc

s = df["hs_code"].dropna().astype("string")
result = pd.Series(index=s.index, dtype="object")

for digits, idx in s.groupby(s.str.len()).groups.items():
    codes = s.loc[idx].tolist()
    desc = get_desc(codes, origin="HS5")
    result.loc[idx] = desc

df.loc[result.index, "desc"] = result
```

---

### 6.4 推荐的数据清洗顺序

1. **把代码列读成字符串**
2. **保留前导 0**（HS/SITC/ISIC 常见）
3. **确认同一批调用位数一致**
4. **先 `drop_duplicates()`，再批量调用**
5. **需要全部匹配时，用长表而不是 object 列硬塞列表**
6. **尽量在同一个 Python 进程里批量完成任务**

最后一点很重要：本包的数据表是**按需加载并在进程内缓存**的，因此在同一个进程里连续调用会更高效。

---

## 7. 常见问题

### Q1. 为什么报“codes with different number of digits”？
因为你一次传入了不同位数的代码。请先分位数分组，再分别调用。

### Q2. 为什么找不到某些代码？
常见原因：

- 没保留前导 0
- 分类版本写错（例如 `HS5` 和 `HS6` 混用）
- 使用了合并版分类，但该函数只支持版本化分类

### Q3. 什么时候该用 `all_matches=True`？
当你要做：

- 多对多分配
- 权重加权
- 保留完整匹配路径

如果你只想快速得到一个主匹配代码，用默认的 `all_matches=False` 即可。

### Q4. `get_product`、`get_desc`、`get_intermediate` 有什么区别？

- `get_desc`：代码 → 描述
- `get_product`：关键词 → 代码
- `get_intermediate`：代码 → 中间品倾向比例

---

## 8. 最小可运行示例

```python
from concordance_py import concord, get_desc, get_product

# 1) 代码描述
print(get_desc(["120600", "854690"], origin="HS5"))

# 2) 代码转换
print(concord(["120600", "854690"], origin="HS", destination="NAICS", dest_digit=6))

# 3) 关键词反查
print(get_product("manu", origin="NAICS2017", digits=4)[:10])
```

