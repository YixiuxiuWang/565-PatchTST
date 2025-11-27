import pandas as pd
import os

# 原始数据路径（你现在的股票CSV）
src_path = os.path.join("dataset", "portfolio_50_daily.csv")  # 如果你叫别的名字就改这里
df = pd.read_csv(src_path)

# 1. 找 Date 列
date_cols = [c for c in df.columns if c.lower() == "date"]
if not date_cols:
    raise ValueError("找不到 Date 列，请确认有一列叫 Date")
date_col = date_cols[0]

# 2. 找所有 *_Close 列（每支股票一个）
close_cols = [c for c in df.columns if c.endswith("_Close")]
if not close_cols:
    raise ValueError("找不到 *_Close 列，比如 AAPL_Close 这种")

# 3. 只保留 Date 和 Close
df[date_col] = pd.to_datetime(df[date_col])
df = df.sort_values(date_col)

out = df[[date_col] + close_cols].copy()

# 4. 列名改成: Date, AAPL, MSFT, ...
tickers = [c.split("_")[0] for c in close_cols]
out.columns = ["date"] + tickers  # 注意这里 date 小写也可以，PatchTST里只要第一列是时间

# 5. 处理缺失值（前向/后向填充）
out = out.ffill().bfill()

# 6. 存成 PatchTST 数据格式
os.makedirs("dataset", exist_ok=True)
dst_path = os.path.join("dataset", "portfolio_close.csv")
out.to_csv(dst_path, index=False)

print("Saved processed dataset to:", dst_path)
print("Shape:", out.shape)
print("Columns:", out.columns.tolist())
import pandas as pd

df = pd.read_csv("./dataset/portfolio_close.csv")
df["dummy_target"] = 0.0
df.to_csv("./dataset/portfolio_close_dummy.csv", index=False)

print("生成 dataset/portfolio_close_dummy.csv 成功！")
print(df.head())
