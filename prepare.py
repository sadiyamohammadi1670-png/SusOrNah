import re
import pandas as pd
from sklearn.model_selection import train_test_split


def clean(t):
    t = re.sub(r"http\S+|www\.\S+", " ", str(t))
    t = re.sub(r"forwarded( many times)?", " ", t, flags=re.I)
    return re.sub(r"\s+", " ", t).strip()


try:
    df = pd.read_csv("data.csv", encoding="utf-8")
except UnicodeDecodeError:
    df = pd.read_csv("data.csv", encoding="latin-1")

df = df.dropna(subset=["text", "label"])
df["text"] = df["text"].map(clean)
df["label"] = df["label"].astype(int)  # 1 = fake, 0 = real
df = df[df["text"].str.len() > 15].drop_duplicates("text")

train, test = train_test_split(df, test_size=0.2, stratify=df["label"], random_state=42)
train.to_csv("train.csv", index=False)
test.to_csv("test.csv", index=False)
print(f"train={len(train)} test={len(test)}")
