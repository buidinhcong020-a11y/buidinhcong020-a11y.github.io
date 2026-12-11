import pandas as pd

tt = pd.read_csv("data/thoitiet.csv")
print("Ngay dau:", tt["time"].min())
print("Ngay cuoi:", tt["time"].max())
print("So ngay:", tt["time"].nunique())
print("So diem:", tt["diem"].nunique())