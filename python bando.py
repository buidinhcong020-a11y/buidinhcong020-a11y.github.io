import geopandas as gpd
import matplotlib.pyplot as plt

xa = gpd.read_file("data/xaphuong.geojson")
xa = xa[xa.geometry.type.isin(["Polygon", "MultiPolygon"])]
print("So xa/phuong:", len(xa))
print(xa[["name"]].head(15))
xa.plot(edgecolor="black", linewidth=0.3)
plt.show()