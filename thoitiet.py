import os, time, requests
import numpy as np
import pandas as pd
import geopandas as gpd
import folium
import branca.colormap as cm
from datetime import date, timedelta
from shapely.geometry import Point
from scipy.spatial import cKDTree

START = "2026-01-01"
END = (date.today() - timedelta(days=2)).isoformat()

CACHE = "thoitiet.csv"
TONG_HOP_FILE = "tong_hop_diem.csv"
TINH_FILE = "tinh.geojson"
XAPHUONG_FILE = "xaphuong.geojson"

# 1. Doc ranh gioi tinh
tinh = gpd.read_file(TINH_FILE).to_crs(4326)
tinh = tinh[tinh.geometry.type.isin(["Polygon", "MultiPolygon"])]
tinh_geom = tinh.geometry.union_all()

# 2. Luoi diem thoi tiet
minx, miny, maxx, maxy = tinh_geom.bounds
pts = []
for lon in np.arange(minx, maxx, 0.25):
    for lat in np.arange(miny, maxy, 0.25):
        if tinh_geom.contains(Point(lon, lat)):
            pts.append((round(float(lat), 3), round(float(lon), 3)))
print("So diem luoi:", len(pts))

# 3. Lay thoi tiet (co cache)
if os.path.exists(CACHE):
    tt = pd.read_csv(CACHE)
else:
    rows = []
    for i, (lat, lon) in enumerate(pts):
        for lan in range(5):
            r = requests.get(
                "https://archive-api.open-meteo.com/v1/archive",
                params={
                    "latitude": lat,
                    "longitude": lon,
                    "start_date": START,
                    "end_date": END,
                    "daily": "temperature_2m_mean,precipitation_sum",
                    "timezone": "Asia/Bangkok",
                },
                timeout=60,
            )
            if r.status_code == 429:
                print("Bi gioi han toc do, cho 30 giay...")
                time.sleep(30)
                continue
            r.raise_for_status()
            break
        d = pd.DataFrame(r.json()["daily"])
        d["diem"] = i
        d["lat"], d["lon"] = lat, lon
        rows.append(d)
        print("Xong diem", i + 1, "/", len(pts))
        time.sleep(2)
    tt = pd.concat(rows, ignore_index=True)
    os.makedirs(os.path.dirname(CACHE) or ".", exist_ok=True)
    tt.to_csv(CACHE, index=False)

# 4. Tong hop theo diem
dm = (
    tt.groupby("diem")
    .agg(
        lat=("lat", "first"),
        lon=("lon", "first"),
        t_tb=("temperature_2m_mean", "mean"),
        mua_tong=("precipitation_sum", "sum"),
    )
    .round(1)
    .reset_index()
)
os.makedirs(os.path.dirname(TONG_HOP_FILE) or ".", exist_ok=True)
dm.to_csv(TONG_HOP_FILE, index=False)

# 5. Ve ban do
m = folium.Map(location=[19.95, 105.4], zoom_start=8, tiles=None)
folium.TileLayer(
    tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}",
    attr="Tiles © Esri",
    name="Esri Street Map",
).add_to(m)

cmap = cm.LinearColormap(
    ["#ffffb2", "#fd8d3c", "#bd0026"],
    vmin=float(dm["t_tb"].min()),
    vmax=float(dm["t_tb"].max()),
    caption="Nhiet do TB tu 01/01/2026 den nay (°C)",
)

xa = gpd.read_file(XAPHUONG_FILE).to_crs(4326)
xa = xa[xa.geometry.type.isin(["Polygon", "MultiPolygon"])].copy()
if "name" not in xa.columns:
    xa["name"] = "xa"
xa["name"] = xa["name"].fillna("")
c = xa.to_crs(32648).centroid.to_crs(4326)
_, idx = cKDTree(dm[["lat", "lon"]].values).query(np.c_[c.y, c.x])
xa["t_tb"] = dm.loc[idx, "t_tb"].values
xa["mua_tong"] = dm.loc[idx, "mua_tong"].values
xa = xa[["name", "t_tb", "mua_tong", "geometry"]]
print("So xa/phuong:", len(xa))

folium.GeoJson(
    xa.__geo_interface__,
    name="Xa/phuong",
    style_function=lambda f: {
        "fillColor": cmap(f["properties"]["t_tb"]),
        "color": "gray",
        "weight": 0.4,
        "fillOpacity": 0.75,
    },
    tooltip=folium.GeoJsonTooltip(
        fields=["name", "t_tb", "mua_tong"],
        aliases=["Xa/phuong", "Nhiet do TB (°C)", "Tong mua (mm)"],
    ),
).add_to(m)
cmap.add_to(m)

folium.GeoJson(
    tinh[["geometry"]].__geo_interface__,
    name="Ranh gioi tinh",
    style_function=lambda x: {"color": "red", "weight": 3, "fillOpacity": 0},
).add_to(m)

for _, r in dm.iterrows():
    folium.CircleMarker(
        [r.lat, r.lon],
        radius=4,
        color="blue",
        fill=True,
        tooltip=f"TB {r.t_tb}°C | Mua {r.mua_tong} mm",
    ).add_to(m)

folium.LayerControl().add_to(m)
m.save("ban_do.html")
print("Da luu ban_do.html")
