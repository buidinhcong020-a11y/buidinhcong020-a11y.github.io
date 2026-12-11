import pandas as pd
import geopandas as gpd
import folium
import plotly.express as px
import streamlit as st
from streamlit_folium import st_folium

st.set_page_config(page_title="Thanh Hóa", layout="wide")

@st.cache_data
def load():
    tt = pd.read_csv("data/thoitiet.csv")
    tt["time"] = pd.to_datetime(tt["time"])
    xa = gpd.read_file("data/xaphuong.geojson").to_crs(4326)
    xa = xa[xa.geometry.type.isin(["Polygon", "MultiPolygon"])].copy()
    xa["name"] = xa["name"].fillna("") if "name" in xa.columns else "xa"
    xa = xa[["name", "geometry"]]
    tinh = gpd.read_file("data/tinh.geojson").to_crs(4326)
    tinh = tinh[tinh.geometry.type.isin(["Polygon", "MultiPolygon"])][["geometry"]]
    return tt, xa, tinh

tt, xa, tinh = load()

# ---------- Thanh bên ----------
diem_info = tt.groupby("diem")[["lat", "lon"]].first().reset_index()

# Tìm xã/phường chứa từng điểm thời tiết để lấy tên
pts = gpd.GeoDataFrame(
    diem_info,
    geometry=gpd.points_from_xy(diem_info["lon"], diem_info["lat"]),
    crs=4326,
)
j = gpd.sjoin(pts, xa[["name", "geometry"]], how="left", predicate="within")
j = j.drop_duplicates(subset="diem").set_index("diem")
ten = diem_info["diem"].map(j["name"]).replace("", None)
diem_info["ten"] = ten.fillna("Vùng biển / ngoài xã")

diem_info["nhan"] = diem_info.apply(
    lambda r: f"{r['ten']} ({r['lat']:.2f}, {r['lon']:.2f})", axis=1)
st.sidebar.header("Cài đặt")
chon = st.sidebar.selectbox("Điểm lấy dữ liệu thời tiết", diem_info["nhan"])
row = diem_info[diem_info["nhan"] == chon].iloc[0]
hien_ten = st.sidebar.checkbox("Hiện tên xã/phường khi rê chuột", value=True)

# ---------- Tiêu đề ----------
st.title("Bản đồ hành chính & thời tiết – Thanh Hóa")
st.caption("Ranh giới: OpenStreetMap (166 xã/phường, không còn cấp huyện) | "
           "Thời tiết: Open-Meteo, từ 01/01/2026 đến nay")

# ---------- Bản đồ ----------
m = folium.Map(location=[19.95, 105.4], zoom_start=8, tiles="OpenStreetMap")
folium.GeoJson(
    xa.__geo_interface__, name="Xã/phường",
    style_function=lambda f: {"color": "#1f5fbf", "weight": 0.8,
                              "fillColor": "#9db8e0", "fillOpacity": 0.35},
    tooltip=folium.GeoJsonTooltip(fields=["name"], aliases=["Xã/phường"]) if hien_ten else None,
).add_to(m)
folium.GeoJson(
    tinh.__geo_interface__, name="Ranh giới tỉnh",
    style_function=lambda f: {"color": "red", "weight": 3, "fillOpacity": 0},
).add_to(m)
for _, r in diem_info.iterrows():
    folium.CircleMarker([r["lat"], r["lon"]], radius=3, color="#555",
                        fill=True, fill_opacity=0.8).add_to(m)
folium.CircleMarker([row["lat"], row["lon"]], radius=9, color="red",
                    fill=True, fill_color="red", fill_opacity=1,
                    tooltip=chon).add_to(m)
st_folium(m, height=520, use_container_width=True, returned_objects=[])

# ---------- Số liệu ----------
d = tt[tt["diem"] == int(row["diem"])].sort_values("time")
st.subheader(f"Thời tiết {chon} "
             f"({d['time'].min():%Y-%m-%d} → {d['time'].max():%Y-%m-%d})")
c1, c2, c3 = st.columns(3)
c1.metric("Nhiệt độ TB", f"{d['temperature_2m_mean'].mean():.1f} °C")
c2.metric("Tổng lượng mưa", f"{d['precipitation_sum'].sum():.0f} mm")
c3.metric("Số ngày dữ liệu", f"{d['time'].nunique()} ngày")

# ---------- Biểu đồ ----------
st.markdown("#### Nhiệt độ theo ngày (°C)")
fig1 = px.line(d, x="time", y="temperature_2m_mean",
               labels={"time": "Ngày", "temperature_2m_mean": "Nhiệt độ TB (°C)"})
fig1.update_traces(line_color="#e03131")
st.plotly_chart(fig1, use_container_width=True)

st.markdown("#### Lượng mưa theo ngày (mm)")
fig2 = px.bar(d, x="time", y="precipitation_sum",
              labels={"time": "Ngày", "precipitation_sum": "Lượng mưa (mm)"})
fig2.update_traces(marker_color="#1c7ed6")
st.plotly_chart(fig2, use_container_width=True)