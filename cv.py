"""CV online bằng Streamlit - tất cả biểu đồ trên một trang, màu tím đậm + tím nhạt.

Chạy:   python -m streamlit run cv_app.py
Cần:    pip install streamlit pandas plotly

Dữ liệu nằm ở PHẦN A. Chỉ cần sửa phần này để cập nhật CV.
"""
import html

import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="CV online - Bùi Đình Công", page_icon="🎓", layout="wide")

# ============================================================================
# PHẦN A. DỮ LIỆU (sửa ở đây)
# ============================================================================
PROFILE = {
    "name": "Bùi Đình Công",
    "subtitle": "Sinh viên ngành Xử lý dữ liệu | Aspiring Data Analyst",
    "school": "FPT Polytechnic",
    "degree": "Xử lý dữ liệu",
    "email": "buidinhcong020@gmail.com",
    "phone": "0337814271",
    "address": "Phú Diễn, Hà Nội",
    "dob": "08/04/2006",
    "github": None,  # ví dụ "https://github.com/ten-ban"
    "about": (
        "Sinh viên Cao đẳng FPT, ngành Xử lý dữ liệu. Đã học Python, Pandas, NumPy, SQL, Tableau "
        "và các môn phân tích, trực quan dữ liệu; có chứng nhận Udemy về phân tích dữ liệu "
        "và trực quan dữ liệu."
    ),
    # Có thể viết dài hơn cho phần Mục tiêu nghề nghiệp
    "objective": "Trở thành một Data Analyst.",
    "goal_short": "Data Analyst",
    "start": "2024-09-01",
    "end": "2027-04-30",
}

# (Môn học, GPA thang 4)
GRADES = [
    ("Phân tích dữ liệu với Pandas", 3.25), ("Dự án mẫu (XLDL)", 2.0), ("Dự án 1 (XLDL)", 3.25),
    ("Phân tích dữ liệu với NumPy", 3.0), ("Trực quan dữ liệu", 2.0), ("Câu chuyện dữ liệu", 2.75),
    ("SQL Cơ bản", 3.0), ("Nhập môn xử lý dữ liệu", 3.25), ("Nhập môn Công nghệ thông tin", 3.25),
    ("Kỹ năng học tập", 3.25), ("Tin học", 3.5),
]

# (Tên chứng chỉ, Đơn vị cấp, Nhóm, Ngày cấp)
CERTS = [
    ("DAT107 - Câu chuyện dữ liệu", "Udemy / FPT POLYTECHNIC", "Data Storytelling", "2025-08-05"),
    ("Data Analysis Essentials Using Excel", "Udemy", "Data Analysis", "2025-04-10"),
    ("Data Warehouse Fundamentals for Beginners", "Udemy", "Data Warehouse", "2026-11-06"),
    ("DAT204 - Kho dữ liệu", "Udemy / FPT POLYTECHNIC", "Data Warehouse", "2026-11-11"),
    ("Mastering Data Visualization: Theory and Foundations", "Udemy", "Data Visualization", "2025-06-06"),
    ("NumPy Masterclass: Python on Data Science & Machine Learning", "Udemy", "NumPy / Python", "2026-08-07"),
    ("DAT103 - Phân tích dữ liệu cơ bản", "Udemy / FPT POLYTECHNIC", "Data Analysis", "2025-03-20"),
    ("DAT105 - Phân tích dữ liệu nâng cao", "Udemy / FPT POLYTECHNIC", "Data Analysis", "2025-05-13"),
    ("DAT203 - Phân tích dữ liệu với NumPy", "Udemy / FPT POLYTECHNIC", "NumPy / Python", "2026-08-07"),
    ("Preprocessing Data with NumPy", "Udemy", "NumPy / Python", "2026-07-18"),
    ("The Complete Power BI Practical Course 2025", "Udemy", "Power BI", "2025-06-11"),
    ("DAT110 - Trực quan dữ liệu nâng cao", "Udemy / FPT POLYTECHNIC", "Data Visualization", "2025-10-08"),
    ("DAT106 - Trực quan dữ liệu cơ bản", "Udemy / FPT POLYTECHNIC", "Data Visualization", "2025-05-12"),
    ("Workshop in Probability and Statistics", "Udemy", "Probability & Statistics", "2025-02-23"),
    ("DAT102 - Xác suất & Thống kê", "Udemy / FPT POLYTECHNIC", "Probability & Statistics", "2025-02-22"),
]

# (Kỹ năng, Skill_category, số tháng kinh nghiệm, mã dự án liên quan)
SKILLS = [
    ("Python", "Programming", 18, "PR005,PR007"),
    ("NumPy", "Data Processing Libraries", 15, "PR007"),
    ("Pandas", "Data Processing Libraries", 16, "PR005"),
    ("Matplotlib", "Data Visualization Tools", 14, ""),
    ("SQL", "Database & Querying", 20, "PR006"),
    ("Excel", "Spreadsheet Tools", 24, ""),
    ("Power BI", "Business Intelligence Tools", 12, "PR001,PR002,PR003"),
    ("DAX", "Data Modeling & Calculations", 10, "PR001,PR002,PR003"),
    ("Tableau", "Data Visualization Tools", 8, "PR004"),
    ("Data Cleaning", "Data Preparation Skills", 18, "PR005,PR007"),
    ("Data Analysis", "Analytical Skills", 18, "PR001,PR002,PR003,PR004,PR005,PR007"),
    ("Data Visualization", "Data Visualization Skills", 16, "PR001,PR003,PR004"),
]

# Điền tên dự án thật, ví dụ {"PR001": "Dashboard bán hàng"}. Chưa có thì hiện mã PR.
PROJECT_NAMES = {}

GROUP_OF = {
    "Programming": "Lập trình & xử lý DL", "Data Processing Libraries": "Lập trình & xử lý DL",
    "Data Preparation Skills": "Lập trình & xử lý DL", "Data Visualization Tools": "Trực quan hóa",
    "Data Visualization Skills": "Trực quan hóa", "Business Intelligence Tools": "BI & mô hình hóa",
    "Data Modeling & Calculations": "BI & mô hình hóa", "Database & Querying": "Cơ sở dữ liệu",
    "Spreadsheet Tools": "Bảng tính", "Analytical Skills": "Phân tích",
}
GROUP_ORDER = ["Lập trình & xử lý DL", "Trực quan hóa", "BI & mô hình hóa",
               "Cơ sở dữ liệu", "Bảng tính", "Phân tích"]

# ============================================================================
# PHẦN B. MÀU SẮC: chỉ 2 màu tím (đậm và nhạt), các sắc độ ở giữa là pha trộn của 2 màu này
# ============================================================================
DARK = "#4b2fa8"    # tím đậm
LIGHT = "#b9a4f0"   # tím nhạt
BG = "#f4f0fb"      # nền rất nhạt (cùng tông tím)
INK = "#2a2147"


def _rgb(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


def shade(t):
    """t = 0 -> tím đậm, t = 1 -> tím nhạt."""
    a, b = _rgb(DARK), _rgb(LIGHT)
    return "#%02x%02x%02x" % tuple(round(a[k] + (b[k] - a[k]) * t) for k in range(3))


def rgba(c, alpha):
    r, g, b = _rgb(c)
    return f"rgba({r},{g},{b},{alpha})"


def ramp(n):
    return [shade(i / max(n - 1, 1)) for i in range(n)]


GROUP_COLORS = dict(zip(GROUP_ORDER, ramp(len(GROUP_ORDER))))

# ============================================================================
# PHẦN C. XỬ LÝ DỮ LIỆU
# ============================================================================
grades = pd.DataFrame(GRADES, columns=["Môn học", "GPA"])
certs = pd.DataFrame(CERTS, columns=["Tên chứng chỉ", "Đơn vị cấp", "Nhóm", "Ngày cấp"])
certs["Ngày cấp"] = pd.to_datetime(certs["Ngày cấp"])
skills = pd.DataFrame(SKILLS, columns=["Kỹ năng", "Loại", "Tháng", "Dự án"])
skills["Nhóm kỹ năng"] = skills["Loại"].map(GROUP_OF).fillna("Phân tích")
skills["DS dự án"] = skills["Dự án"].apply(lambda s: [x.strip() for x in s.split(",") if x.strip()])

start, end = pd.Timestamp(PROFILE["start"]), pd.Timestamp(PROFILE["end"])
today = pd.Timestamp.today().normalize()
months_studied = max((today.year - start.year) * 12 + today.month - start.month, 0)
mean_gpa = grades["GPA"].mean()

# màu cố định cho từng nhóm chứng chỉ (xếp theo số lượng)
_cat_counts = certs["Nhóm"].value_counts()
_cats_sorted = sorted(_cat_counts.index, key=lambda c: (-_cat_counts[c], c))
CAT_COLORS = dict(zip(_cats_sorted, ramp(len(_cats_sorted))))

# ============================================================================
# PHẦN D. BỘ LỌC (thanh bên)
# ============================================================================
st.sidebar.header("🎛️ Bộ lọc")
all_groups = [g for g in GROUP_ORDER if g in skills["Nhóm kỹ năng"].unique()]
sel_groups = st.sidebar.multiselect("Nhóm kỹ năng", all_groups, default=all_groups)
sel_cats = st.sidebar.multiselect("Nhóm chứng chỉ", _cats_sorted, default=_cats_sorted)
_dmin, _dmax = certs["Ngày cấp"].min().date(), certs["Ngày cấp"].max().date()
date_range = st.sidebar.date_input("Khoảng thời gian (ngày cấp chứng chỉ)", value=(_dmin, _dmax),
                                   min_value=_dmin, max_value=_dmax, format="DD/MM/YYYY")
if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    d_from, d_to = pd.Timestamp(date_range[0]), pd.Timestamp(date_range[1])
else:
    d_from, d_to = pd.Timestamp(_dmin), pd.Timestamp(_dmax)
    st.sidebar.caption("Hãy chọn đủ ngày bắt đầu và ngày kết thúc.")
gpa_range = st.sidebar.slider("Lọc môn học theo GPA (thang 4)", 0.0, 4.0, (0.0, 4.0), 0.25)

sdf = skills[skills["Nhóm kỹ năng"].isin(sel_groups)].copy()
cdf = certs[certs["Nhóm"].isin(sel_cats) & certs["Ngày cấp"].between(d_from, d_to)].copy()

# ============================================================================
# PHẦN E. GIAO DIỆN (CSS)
# ============================================================================
st.markdown(
    f"""
<style>
.stApp {{ background:{BG}; color:{INK}; }}
.block-container {{ max-width:1250px; padding-top:1.5rem; }}
div[data-testid="stVerticalBlockBorderWrapper"] {{
    background:#fff; border:1px solid #ddd4f1 !important; border-radius:14px;
}}
.hero {{
    background:linear-gradient(120deg,{DARK} 0%,{shade(0.55)} 60%,{LIGHT} 100%);
    border-radius:22px; padding:34px 40px 30px 40px; color:#fff;
    box-shadow:0 10px 30px rgba(75,47,168,.25); margin-bottom:18px;
}}
.avatar {{
    width:84px; height:84px; border-radius:50%; background:rgba(255,255,255,.22);
    border:4px solid rgba(255,255,255,.65); display:flex; align-items:center; justify-content:center;
    font-size:30px; font-weight:800; margin-bottom:18px;
}}
.hero h1 {{ color:#fff; font-size:44px; font-weight:800; letter-spacing:.5px; margin:0 0 6px 0; padding:0; }}
.hero .sub {{ font-size:19px; font-weight:700; margin-bottom:12px; }}
.hero .edu {{ font-size:15px; opacity:.95; margin-bottom:16px; }}
.pill {{
    display:inline-block; background:rgba(255,255,255,.16); border:1px solid rgba(255,255,255,.4);
    border-radius:999px; padding:7px 16px; margin:0 8px 8px 0; font-size:14px; color:#fff;
}}
.pill a {{ color:#fff; text-decoration:underline; }}
.intro {{
    background:#fff; border-radius:16px; padding:24px 26px; min-height:210px;
    box-shadow:0 4px 18px rgba(75,47,168,.08);
}}
.intro.a {{ border-top:6px solid {DARK}; }}
.intro.b {{ border-top:6px solid {LIGHT}; }}
.intro h3 {{ color:{DARK}; margin:0 0 12px 0; font-size:24px; padding:0; }}
.intro p {{ font-size:16px; line-height:1.7; margin:0; color:{INK}; }}
.kpi {{ border-radius:14px; padding:16px 18px; text-align:center; }}
.kpi .v {{ font-size:34px; font-weight:800; line-height:1.15; }}
.kpi .l {{ font-size:13px; margin-top:4px; opacity:.9; }}
.ct {{ color:{DARK}; font-weight:800; font-size:18px; margin-bottom:2px; }}
.cs {{ color:#6b6485; font-size:12.5px; margin-bottom:6px; }}
.clist {{ max-height:430px; overflow-y:auto; }}
.crow {{ display:flex; align-items:center; gap:8px; padding:6px 8px; font-size:13px; border-radius:6px; }}
.crow:nth-child(odd) {{ background:{BG}; }}
.dot {{ width:10px; height:10px; border-radius:50%; flex:none; }}
.cname {{ flex:1; }}
.cdate {{ color:#6b6485; flex:none; }}
</style>
""",
    unsafe_allow_html=True,
)

# ============================================================================
# PHẦN F. HERO + GIỚI THIỆU + KPI
# ============================================================================
words = PROFILE["name"].split()
initials = (words[0][0] + words[-1][0]).upper()
pills = [f"✉️ {PROFILE['email']}", f"📱 {PROFILE['phone']}", f"📍 {PROFILE['address']}", f"🎂 {PROFILE['dob']}"]
pill_html = "".join(f'<span class="pill">{html.escape(p)}</span>' for p in pills)
if PROFILE.get("github"):
    pill_html += f'<span class="pill">🐙 <a href="{PROFILE["github"]}" target="_blank">GitHub</a></span>'

st.markdown(
    '<div class="hero">'
    f'<div class="avatar">{initials}</div>'
    f'<h1>{html.escape(PROFILE["name"].upper())}</h1>'
    f'<div class="sub">{html.escape(PROFILE["subtitle"])}</div>'
    f'<div class="edu">🎓 <b>{html.escape(PROFILE["school"])}</b> · {html.escape(PROFILE["degree"])} · '
    f'GPA {mean_gpa * 2.5:.1f}/10 · Đang theo học · Dự kiến tốt nghiệp {end.year}</div>'
    f'<div>{pill_html}</div>'
    "</div>",
    unsafe_allow_html=True,
)

c1, c2 = st.columns(2)
c1.markdown(f'<div class="intro a"><h3>👩‍💻 Giới thiệu</h3><p>{html.escape(PROFILE["about"])}</p></div>',
            unsafe_allow_html=True)
c2.markdown(f'<div class="intro b"><h3>🎯 Mục tiêu nghề nghiệp</h3><p>{html.escape(PROFILE["objective"])}</p></div>',
            unsafe_allow_html=True)

st.write("")
kpis = [
    (f"{mean_gpa:.2f}", f"TB điểm {len(grades)} môn (thang 4)", DARK, "#fff"),
    (str(len(cdf)), "chứng chỉ đã nhận", shade(0.35), "#fff"),
    (str(len(sdf)), "kỹ năng chuyên môn", shade(0.7), "#2a1a63"),
    (str(months_studied), f"tháng học (từ {start:%m/%Y})", LIGHT, "#2a1a63"),
]
for col, (v, l, bg, fg) in zip(st.columns(4), kpis):
    col.markdown(f'<div class="kpi" style="background:{bg};color:{fg};">'
                 f'<div class="v">{v}</div><div class="l">{l}</div></div>', unsafe_allow_html=True)
st.write("")


# ============================================================================
# PHẦN G. HÀM TIỆN ÍCH CHO BIỂU ĐỒ
# ============================================================================
def section(title, sub=""):
    box = st.container(border=True)
    box.markdown(f'<div class="ct">{title}</div><div class="cs">{sub}</div>', unsafe_allow_html=True)
    return box


def style(fig, height=None, **kw):
    opts = dict(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=10, r=10, t=10, b=10), font=dict(color=INK, size=12), height=height)
    opts.update(kw)
    fig.update_layout(**opts)
    return fig


# ============================================================================
# HÀNG 1: kinh nghiệm kỹ năng | treemap chứng chỉ
# ============================================================================
left, right = st.columns([3, 2])

with left:
    box = section("Kỹ năng & số tháng kinh nghiệm",
                  f"{len(sdf)} kỹ năng" + (f" · nhiều nhất: {sdf.sort_values('Tháng').iloc[-1]['Kỹ năng']} "
                                          f"({int(sdf['Tháng'].max())} tháng)" if len(sdf) else ""))
    if sdf.empty:
        box.info("Chưa chọn nhóm kỹ năng nào ở thanh bên.")
    else:
        top = sdf.sort_values("Tháng")
        fig = px.bar(top, x="Tháng", y="Kỹ năng", color="Nhóm kỹ năng", orientation="h", text="Tháng",
                     color_discrete_map=GROUP_COLORS, category_orders={"Kỹ năng": list(top["Kỹ năng"])})
        fig.update_traces(textposition="outside", width=0.62)
        style(fig, max(380, 30 * len(top) + 90),
              legend=dict(orientation="h", y=-0.12, title=None), xaxis=dict(visible=False),
              yaxis=dict(title=None))
        box.plotly_chart(fig, key="skill_bar")

with right:
    box = section("Phân bố danh mục chứng chỉ", f"Tổng {len(cdf)} chứng chỉ · {cdf['Nhóm'].nunique()} nhóm chủ đề")
    if cdf.empty:
        box.info("Không có chứng chỉ phù hợp bộ lọc.")
    else:
        cc = cdf["Nhóm"].value_counts()
        labels, vals = list(cc.index), list(cc.values)
        cols = [CAT_COLORS[x] for x in labels]
        txt = ["#fff" if CAT_COLORS[x] in ramp(len(_cats_sorted))[:4] else DARK for x in labels]
        fig = go.Figure(go.Treemap(
            labels=labels, parents=[""] * len(labels), values=vals,
            marker=dict(colors=cols, line=dict(width=3, color="#fff")),
            text=[f"{v} chứng chỉ ({v / sum(vals) * 100:.1f}%)" for v in vals],
            texttemplate="<b>%{label}</b><br>%{text}", textfont=dict(color=txt, size=13),
            hovertemplate="<b>%{label}</b><br>%{value} chứng chỉ<extra></extra>",
        ))
        style(fig, max(380, 30 * len(sdf) + 90))
        box.plotly_chart(fig, key="cert_treemap")

# ============================================================================
# HÀNG 2: ma trận kỹ năng x dự án | radar theo nhóm
# ============================================================================
left, right = st.columns([3, 2])
with left:
    box = section("Kỹ năng đã dùng trong các dự án", "Số trong ngoặc = số dự án đã dùng kỹ năng đó")
    pids = sorted({p for lst in sdf["DS dự án"] for p in lst})
    if sdf.empty or not pids:
        box.info("Chưa có dữ liệu kỹ năng gắn với dự án.")
    else:
        z = [[1 if p in lst else 0 for p in pids] for lst in sdf["DS dự án"]]
        ylab = [f"{n} ({len(l)})" for n, l in zip(sdf["Kỹ năng"], sdf["DS dự án"])]
        fig = go.Figure(go.Heatmap(
            z=z, x=[PROJECT_NAMES.get(p, p) for p in pids], y=ylab, xgap=3, ygap=3, showscale=False,
            colorscale=[[0, BG], [1, DARK]], hovertemplate="%{y} · %{x}<extra></extra>"))
        style(fig, max(380, 28 * len(sdf) + 90), yaxis=dict(autorange="reversed"),
              xaxis=dict(side="top"))
        box.plotly_chart(fig, key="matrix")

with right:
    box = section("Hồ sơ kỹ năng theo nhóm", "Kinh nghiệm cao nhất (tháng) trong mỗi nhóm")
    grp = sdf.groupby("Nhóm kỹ năng")["Tháng"].max().reindex(all_groups).dropna()
    if len(grp) < 3:
        box.info("Chọn ít nhất 3 nhóm kỹ năng để hiển thị radar.")
    else:
        cats_r, vals_r = list(grp.index), list(grp.values)
        fig = go.Figure(go.Scatterpolar(
            r=vals_r + vals_r[:1], theta=cats_r + cats_r[:1], fill="toself", fillcolor=rgba(DARK, 0.25),
            line=dict(color=DARK, width=2), marker=dict(color=DARK, size=7),
            hovertemplate="%{theta}: %{r} tháng<extra></extra>"))
        style(fig, max(380, 28 * len(sdf) + 90), margin=dict(l=50, r=50, t=30, b=30),
              polar=dict(radialaxis=dict(visible=True, gridcolor="#e3daf5"), bgcolor="rgba(0,0,0,0)"),
              showlegend=False)
        box.plotly_chart(fig, key="radar")

# ============================================================================
# HÀNG 3: điểm theo môn | donut | danh sách chứng chỉ
# ============================================================================
c_grade, c_donut, c_list = st.columns([3, 2, 3])

with c_grade:
    g_all = grades[grades["GPA"].between(gpa_range[0], gpa_range[1])]
    box = section("Kết quả học tập theo môn",
                  f"Hiển thị {len(g_all)}/{len(grades)} môn · thang 4.0 · TB cộng cả {len(grades)} môn: {mean_gpa:.2f}")
    if g_all.empty:
        box.info("Không có môn nào trong khoảng GPA đã chọn.")
    else:
        g = g_all.sort_values(["GPA", "Môn học"])
        colors = [DARK if v >= mean_gpa else LIGHT for v in g["GPA"]]
        fig = go.Figure()
        fig.add_trace(go.Bar(x=g["GPA"], y=g["Môn học"], orientation="h", width=0.07, marker_color=colors,
                             hoverinfo="skip"))
        fig.add_trace(go.Scatter(x=g["GPA"], y=g["Môn học"], mode="markers+text",
                                 text=[f"{v:.2f}" for v in g["GPA"]], textposition="middle right",
                                 marker=dict(size=11, color=colors),
                                 hovertemplate="<b>%{y}</b><br>GPA: %{x:.2f}<extra></extra>"))
        fig.add_vline(x=mean_gpa, line_dash="dash", line_color=shade(0.5), annotation_text=f"TB {mean_gpa:.2f}",
                      annotation_position="top")
        style(fig, 460, showlegend=False, xaxis=dict(range=[0, 4.4], visible=False), yaxis=dict(title=None),
              margin=dict(l=10, r=10, t=30, b=10))
        box.plotly_chart(fig, key="grades")
        box.caption(f"● đậm: GPA ≥ mức trung bình ({mean_gpa:.2f}) · ● nhạt: dưới mức trung bình")

with c_donut:
    box = section("Cơ cấu kinh nghiệm", "Tỷ trọng tháng theo nhóm kỹ năng")
    if sdf.empty:
        box.info("Chưa chọn nhóm kỹ năng.")
    else:
        gm = sdf.groupby("Nhóm kỹ năng")["Tháng"].sum().reindex(all_groups).dropna()
        fig = go.Figure(go.Pie(labels=list(gm.index), values=list(gm.values), hole=0.6, sort=False,
                               marker=dict(colors=[GROUP_COLORS[x] for x in gm.index],
                                           line=dict(color="#fff", width=2)),
                               textinfo="percent", hovertemplate="%{label}: %{value} tháng (%{percent})<extra></extra>"))
        fig.add_annotation(text=f"<b>{len(sdf)}</b><br>kỹ năng", showarrow=False, font=dict(size=20, color=DARK))
        style(fig, 460, legend=dict(orientation="h", y=-0.05, font=dict(size=11)))
        box.plotly_chart(fig, key="donut")

with c_list:
    box = section("Danh sách chứng chỉ", "Mới nhất trước · FPT POLYTECHNIC / Udemy")
    if cdf.empty:
        box.info("Không có chứng chỉ phù hợp bộ lọc.")
    else:
        lst = cdf.sort_values("Ngày cấp", ascending=False)
        rows = "".join(
            f'<div class="crow"><span class="dot" style="background:{CAT_COLORS[r["Nhóm"]]}"></span>'
            f'<span class="cname">{html.escape(r["Tên chứng chỉ"])}</span>'
            f'<span class="cdate">{r["Ngày cấp"]:%m/%Y}</span></div>'
            for _, r in lst.iterrows()
        )
        box.markdown(f'<div class="clist">{rows}</div>', unsafe_allow_html=True)

# ============================================================================
# HÀNG 4: lộ trình học tập & chứng chỉ
# ============================================================================
box = section("Lộ trình học tập & chứng chỉ",
              f"Từ {start:%m/%Y} đến nay: {months_studied} tháng học, {len(cdf)} chứng chỉ · "
              f"dự kiến tốt nghiệp {end:%m/%Y}")
rows_lbl = ["Học vấn"] + [c for c in _cats_sorted if c in sel_cats] + ["Mục tiêu"]
n = len(rows_lbl)
d = lambda ts: pd.Timestamp(ts).strftime("%Y-%m-%d")

fig = go.Figure()
split = min(today, end)
fig.add_shape(type="rect", x0=d(start), x1=d(split), y0=-0.3, y1=0.3, fillcolor=DARK, line_width=0, layer="below")
fig.add_shape(type="rect", x0=d(split), x1=d(end), y0=-0.3, y1=0.3, fillcolor=rgba(LIGHT, 0.6), line_width=0)
fig.add_trace(go.Scatter(x=[d(start + (split - start) / 2)], y=[0], mode="text",
                         text=[f"{PROFILE['school']} · Xử lý dữ liệu"], textfont=dict(color="#fff", size=12),
                         hoverinfo="skip"))
for i, row_name in enumerate(rows_lbl):
    if i % 2 == 0:
        fig.add_shape(type="rect", xref="paper", x0=0, x1=1, y0=i - 0.5, y1=i + 0.5, fillcolor=BG,
                      line_width=0, layer="below")

cdf = cdf.sort_values("Ngày cấp")
cdf["off"] = cdf.groupby(["Nhóm", "Ngày cấp"]).cumcount() * 0.22
for cat, sub in cdf.groupby("Nhóm"):
    yi = rows_lbl.index(cat)
    fig.add_trace(go.Scatter(
        x=[d(t) for t in sub["Ngày cấp"]], y=[yi + o - 0.11 * (len(sub[sub['Ngày cấp'] == t]) - 1)
                                              for t, o in zip(sub["Ngày cấp"], sub["off"])],
        mode="markers", marker=dict(size=13, color=CAT_COLORS[cat], line=dict(color="#fff", width=1.5)),
        customdata=sub["Tên chứng chỉ"], hovertemplate="<b>%{customdata}</b><br>%{x}<extra></extra>"))

fig.add_shape(type="line", x0=d(today), x1=d(today), y0=-0.7, y1=n - 0.4, line=dict(color=DARK, dash="dash", width=1.5))
fig.add_annotation(x=d(today), y=-0.72, text=f"Hôm nay {today:%d/%m/%Y}", showarrow=False, yanchor="bottom",
                   font=dict(color=DARK, size=11))
fig.add_shape(type="line", x0=d(today), x1=d(end), y0=n - 1, y1=n - 1, line=dict(color=LIGHT, dash="dot", width=2))
fig.add_trace(go.Scatter(x=[d(end)], y=[n - 1], mode="markers+text", text=[f"Mục tiêu: {PROFILE['goal_short']}  "],
                         textposition="middle left", textfont=dict(color=DARK, size=12),
                         marker=dict(symbol="star", size=22, color=LIGHT, line=dict(color=DARK, width=1.5)),
                         hoverinfo="skip"))
style(fig, 60 * n + 90, showlegend=False, margin=dict(l=10, r=20, t=30, b=10),
      xaxis=dict(type="date", range=["2024-08-01", "2027-06-15"], tickformat="%m/%Y", dtick="M3",
                 gridcolor="#e8e0f6"),
      yaxis=dict(tickvals=list(range(n)), ticktext=rows_lbl, range=[n - 0.4, -0.75], showgrid=False,
                 zeroline=False))
box.plotly_chart(fig, key="timeline")

st.caption("Biểu đồ được tạo bằng Python (pandas · Plotly · Streamlit) từ dữ liệu cá nhân.")
