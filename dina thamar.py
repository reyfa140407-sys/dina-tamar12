"""
Linear Algebra Final Project
Interactive Web Application (Streamlit)

Menu 0: Cover & Team
Menu 1: Vector Operations and Visualization
Menu 2: Geometric Transformations
"""
from __future__ import annotations

import base64
import io
import math
from pathlib import Path

import numpy as np
import plotly.graph_objects as go
import streamlit as st
from PIL import Image, ImageDraw, ImageOps

st.set_page_config(
    page_title="Linear Algebra Interactive App",
    page_icon="📐",
    layout="wide",
)

BASE_DIR = Path(__file__).resolve().parent

BLUE, ORANGE, GREEN = "#1f77b4", "#ff7f0e", "#2ca02c"
RED, PURPLE, GRAY = "#d62728", "#9467bd", "#7f7f7f"
EPS = 1e-9

MENU_COVER = "Cover & Team"
MENU_VECTORS = "Vector Operations and Visualization"
MENU_TRANSFORMS = "Geometric Transformations"
MENU_OPTIONS = [MENU_COVER, MENU_VECTORS, MENU_TRANSFORMS]

TEAM_MEMBERS = [
    {
        "name": "Dina",
        "nim": "004202500091",
        "role": "Member 1",
        "files": [
            "member1.jpg.jpeg",
            "member1.jpg",
            "member1.jpeg",
            "member1.png",
            "member1.webp",
        ],
        "accent": "#f4b6c2",  # pastel rose
        "bg": "#fff0f4",
        "initial": "D",
    },
    {
        "name": "Abyyan",
        "nim": "004202500096",
        "role": "Member 2",
        "files": [
            "member2.jpg.jpeg",
            "member2.jpg",
            "member2.jpeg",
            "member2.png",
            "member2.webp",
        ],
        "accent": "#a7d8f0",  # pastel sky
        "bg": "#eef8fd",
        "initial": "A",
    },
    {
        "name": "Thamar",
        "nim": "004202500144",
        "role": "Member 3",
        "files": [
            "member3.jpg",
            "member3.jpeg",
            "member3.jpg.jpeg",
            "member3.png",
            "member3.webp",
        ],
        "accent": "#c9b8e8",  # pastel lavender
        "bg": "#f4f0fb",
        "initial": "T",
    },
]


# =====================================================================
# Theme & UI Styling (Pastel)
# =====================================================================
def apply_pastel_theme():
    st.markdown(
        """
<style>
.stApp {
    background: linear-gradient(160deg, #fff9fc 0%, #f6f3ff 50%, #f2f9ff 100%);
    color: #2f2a3b;
}
[data-testid="stHeader"] {
    background: transparent;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #fceef5 0%, #efeaff 55%, #e8f4fc 100%);
    border-right: 1px solid #e6dcf5;
}
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #352f44 !important;
}
.la-hero {
    background: linear-gradient(135deg, #ffe6ef 0%, #ece4ff 52%, #dff2ff 100%);
    border: 1.5px solid #e5d8f5;
    border-radius: 26px;
    padding: 40px 36px;
    text-align: center;
    margin-bottom: 28px;
    box-shadow: 0 12px 28px rgba(130, 110, 165, 0.10);
}
.la-badge {
    display: inline-block;
    background: rgba(255, 255, 255, 0.85);
    color: #6b5492;
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 1.4px;
    text-transform: uppercase;
    padding: 6px 16px;
    border-radius: 999px;
    border: 1px solid #ddd0f2;
    margin-bottom: 14px;
}
.la-hero-title {
    font-size: 2.35rem;
    font-weight: 800;
    color: #2f2842;
    margin: 4px 0 10px 0;
    line-height: 1.2;
}
.la-hero-sub {
    font-size: 1.03rem;
    color: #544b6b;
    max-width: 720px;
    margin: 0 auto;
    line-height: 1.6;
}
.la-section-title {
    font-size: 1.38rem;
    font-weight: 750;
    color: #352f44;
    margin: 22px 0 14px 0;
    text-align: center;
}
.la-feature-card {
    background: rgba(255, 255, 255, 0.88);
    border: 1.5px solid #e6def5;
    border-radius: 20px;
    padding: 22px 24px;
    margin-bottom: 10px;
    box-shadow: 0 8px 20px rgba(130, 110, 165, 0.08);
    min-height: 145px;
}
.la-feature-title {
    font-size: 1.12rem;
    font-weight: 700;
    color: #352f44;
    margin-bottom: 8px;
}
.la-feature-desc {
    font-size: 0.94rem;
    color: #5a5170;
    line-height: 1.55;
    margin: 0;
}
.la-member-card {
    background: rgba(255, 255, 255, 0.94);
    border: 2px solid #e5d8f5;
    border-radius: 24px;
    padding: 28px 20px 24px 20px;
    text-align: center;
    box-shadow: 0 10px 24px rgba(130, 110, 165, 0.10);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
    margin-bottom: 14px;
}
.la-member-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 16px 32px rgba(130, 110, 165, 0.16);
}
.la-avatar-ring {
    width: 176px;
    height: 176px;
    border-radius: 50%;
    padding: 6px;
    margin: 0 auto 16px auto;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 6px 16px rgba(120, 100, 150, 0.15);
}
.la-avatar-img {
    width: 100%;
    height: 100%;
    border-radius: 50%;
    object-fit: cover;
    border: 4px solid #ffffff;
    display: block;
}
.la-avatar-fallback {
    width: 100%;
    height: 100%;
    border-radius: 50%;
    border: 4px solid #ffffff;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 3.4rem;
    font-weight: 800;
}
.la-role-pill {
    display: inline-block;
    font-size: 0.76rem;
    font-weight: 700;
    letter-spacing: 0.6px;
    text-transform: uppercase;
    padding: 4px 13px;
    border-radius: 999px;
    margin-bottom: 10px;
}
.la-member-name {
    font-size: 1.28rem;
    font-weight: 750;
    color: #2f2842;
    margin: 0 0 4px 0;
}
.la-member-nim {
    font-size: 0.94rem;
    color: #635a7a;
    font-weight: 500;
    letter-spacing: 0.4px;
    margin: 0;
}
.stButton > button {
    background: linear-gradient(135deg, #f7d6e4 0%, #dfd4fb 100%);
    color: #2f2842 !important;
    border: 1px solid #d7c7f0 !important;
    border-radius: 12px !important;
    font-weight: 600 !important;
    padding: 0.45rem 1.1rem !important;
}
.stButton > button:hover {
    background: linear-gradient(135deg, #f2c3d8 0%, #d2c2fa 100%);
    border-color: #c2aee8 !important;
}
</style>
""",
        unsafe_allow_html=True,
    )


def go_to(page_name: str):
    st.session_state["menu_choice"] = page_name


def load_photo_b64(
    filenames: list[str], size: tuple[int, int] = (380, 380)
) -> tuple[str | None, str | None]:
    """Find and crop a team member photo cleanly into a square base64 JPEG."""
    if not BASE_DIR.exists():
        return None, None
    existing = {p.name.lower(): p for p in BASE_DIR.iterdir() if p.is_file()}
    for fname in filenames:
        path = existing.get(fname.lower())
        if path is None:
            continue
        try:
            with Image.open(path) as raw:
                rgba = ImageOps.exif_transpose(raw).convert("RGBA")
                bg = Image.new("RGBA", rgba.size, (255, 255, 255, 255))
                bg.alpha_composite(rgba)
                cropped = ImageOps.fit(
                    bg.convert("RGB"),
                    size,
                    method=Image.Resampling.LANCZOS,
                    centering=(0.5, 0.25),
                )
            buf = io.BytesIO()
            cropped.save(buf, format="JPEG", quality=90)
            return base64.b64encode(buf.getvalue()).decode("ascii"), path.name
        except Exception:
            continue
    return None, None


# =====================================================================
# MENU 0: Cover & Team
# =====================================================================
def page_cover():
    hero_html = (
        '<div class="la-hero">'
        '<div class="la-badge">Linear Algebra • Final Project</div>'
        '<div class="la-hero-title">📐 Interactive Linear Algebra Web App</div>'
        '<p class="la-hero-sub">'
        'Aplikasi web interaktif berbasis Python dan Streamlit untuk menghitung '
        'serta memvisualisasikan operasi vektor 2D/3D dan transformasi geometris '
        'berbasis matriks secara real-time.'
        '</p>'
        '</div>'
    )
    st.markdown(hero_html, unsafe_allow_html=True)

    st.markdown('<div class="la-section-title">👥 Meet Our Team</div>', unsafe_allow_html=True)
    cols = st.columns(3, gap="medium")
    for col, member in zip(cols, TEAM_MEMBERS):
        b64, _ = load_photo_b64(member["files"])
        if b64 is not None:
            avatar_html = (
                f'<div class="la-avatar-ring" style="background:{member["accent"]};">'
                f'<img src="data:image/jpeg;base64,{b64}" alt="{member["name"]}" class="la-avatar-img"/>'
                f'</div>'
            )
        else:
            avatar_html = (
                f'<div class="la-avatar-ring" style="background:{member["accent"]};">'
                f'<div class="la-avatar-fallback" style="background:{member["bg"]};color:#4a3f6b;">'
                f'{member["initial"]}'
                f'</div></div>'
            )
        card_html = (
            f'<div class="la-member-card" style="border-color:{member["accent"]};">'
            f'{avatar_html}'
            f'<div class="la-role-pill" style="background:{member["bg"]};color:#4a3f6b;border:1px solid {member["accent"]};">{member["role"]}</div>'
            f'<div class="la-member-name">{member["name"]}</div>'
            f'<div class="la-member-nim">ID: {member["nim"]}</div>'
            f'</div>'
        )
        with col:
            st.markdown(card_html, unsafe_allow_html=True)

    st.markdown('<div class="la-section-title">✨ Features & Modules</div>', unsafe_allow_html=True)
    f1, f2 = st.columns(2, gap="medium")
    with f1:
        st.markdown(
            '<div class="la-feature-card" style="border-color:#f4c2d0;">'
            '<div class="la-feature-title">🧮 Vector Operations & Visualization</div>'
            '<p class="la-feature-desc">'
            'Penjumlahan, pengurangan, perkalian skalar, dot product, cross product (3D), '
            'magnitudo, sudut antar vektor, dan proyeksi vektor lengkap dengan langkah LaTeX '
            'serta grafik interaktif 2D/3D.'
            '</p></div>',
            unsafe_allow_html=True,
        )
        st.button(
            "Buka Vector Operations →",
            on_click=go_to,
            args=(MENU_VECTORS,),
            key="go_vectors",
        )
    with f2:
        st.markdown(
            '<div class="la-feature-card" style="border-color:#bddcf7;">'
            '<div class="la-feature-title">🖼️ Geometric Transformations</div>'
            '<p class="la-feature-desc">'
            'Unggah gambar dan terapkan rotasi, scaling, refleksi, shearing, atau translasi. '
            'Dilengkapi matriks homogen 3×3 simbolik & numerik, determinan, perbandingan '
            'sebelum–sesudah, serta unduh hasil PNG.'
            '</p></div>',
            unsafe_allow_html=True,
        )
        st.button(
            "Buka Geometric Transformations →",
            on_click=go_to,
            args=(MENU_TRANSFORMS,),
            key="go_transforms",
        )


# =====================================================================
# Helper: formatting (LaTeX)
# =====================================================================
def clean(x) -> float:
    x = float(x)
    return 0.0 if abs(x) < 1e-12 else x


def num(x) -> str:
    return f"{clean(x):.4g}"


def vec_tex(v) -> str:
    return r"\begin{bmatrix}" + r"\\".join(num(c) for c in v) + r"\end{bmatrix}"


def mat_tex(M) -> str:
    rows = [" & ".join(num(c) for c in row) for row in M]
    return r"\begin{bmatrix}" + r"\\".join(rows) + r"\end{bmatrix}"


# =====================================================================
# Helper: plotting
# =====================================================================
def V(name, end, color, start=None, dash="solid"):
    """Vector specification for plotting."""
    end = np.asarray(end, dtype=float)
    start = np.zeros_like(end) if start is None else np.asarray(start, dtype=float)
    return dict(name=name, start=start, end=end, color=color, dash=dash)


def _rgba(hex_color: str, alpha: float) -> str:
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return f"rgba({r},{g},{b},{alpha})"


def _limit(vectors, polygons, curves) -> float:
    pts = []
    for v in vectors:
        pts += [v["start"], v["end"]]
    for p, _, _ in polygons:
        pts += list(p)
    for c, _, _, _ in curves:
        pts += list(c)
    m = max((float(np.max(np.abs(p))) for p in pts), default=1.0)
    return max(m, 1.0) * 1.2


def angle_arc(a, b, radius, n=40):
    """Points of an arc (any dimension) between vectors a and b."""
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    if na < EPS or nb < EPS:
        return None
    ua, ub = a / na, b / nb
    theta = math.acos(float(np.clip(ua @ ub, -1.0, 1.0)))
    if theta < 1e-6 or abs(theta - math.pi) < 1e-6:
        return None
    pts = [
        (math.sin((1 - s) * theta) * ua + math.sin(s * theta) * ub) / math.sin(theta)
        for s in np.linspace(0, 1, n)
    ]
    return radius * np.array(pts)


def plot_2d(vectors, polygons=(), curves=()):
    L = _limit(vectors, polygons, curves)
    fig = go.Figure()
    for pts, name, color in polygons:
        closed = np.vstack([pts, pts[:1]])
        fig.add_trace(go.Scatter(
            x=closed[:, 0], y=closed[:, 1], mode="lines", fill="toself",
            fillcolor=_rgba(color, 0.2), line=dict(color=color, width=1, dash="dot"),
            name=name, hoverinfo="skip"))
    for pts, name, color, dash in curves:
        fig.add_trace(go.Scatter(
            x=pts[:, 0], y=pts[:, 1], mode="lines",
            line=dict(color=color, width=2, dash=dash), name=name, hoverinfo="skip"))
    for v in vectors:
        s, e = v["start"], v["end"]
        fig.add_trace(go.Scatter(
            x=[s[0], e[0]], y=[s[1], e[1]], mode="lines",
            line=dict(color=v["color"], width=3, dash=v["dash"]), name=v["name"],
            hovertemplate=f"{v['name']}<br>({e[0]:.3g}, {e[1]:.3g})<extra></extra>"))
        if np.linalg.norm(e - s) > EPS:
            fig.add_annotation(
                x=e[0], y=e[1], ax=s[0], ay=s[1], xref="x", yref="y",
                axref="x", ayref="y", text="", showarrow=True, arrowhead=3,
                arrowsize=1.3, arrowwidth=3, arrowcolor=v["color"])
    fig.update_layout(
        height=520, margin=dict(l=10, r=10, t=10, b=10), plot_bgcolor="white",
        paper_bgcolor="white", font=dict(color="#222"),
        xaxis=dict(range=[-L, L], title="x", gridcolor="#e0e0e0",
                   zeroline=True, zerolinecolor="#444", zerolinewidth=1.5),
        yaxis=dict(range=[-L, L], title="y", gridcolor="#e0e0e0", scaleanchor="x",
                   scaleratio=1, zeroline=True, zerolinecolor="#444", zerolinewidth=1.5),
        legend=dict(orientation="h", yanchor="top", y=-0.12, x=0))
    return fig


def plot_3d(vectors, polygons=(), curves=()):
    L = _limit(vectors, polygons, curves)
    fig = go.Figure()
    for pts, name, color in polygons:
        n = len(pts)
        fig.add_trace(go.Mesh3d(
            x=pts[:, 0], y=pts[:, 1], z=pts[:, 2],
            i=[0] * (n - 2), j=list(range(1, n - 1)), k=list(range(2, n)),
            color=color, opacity=0.25, name=name, showlegend=True, hoverinfo="skip"))
        closed = np.vstack([pts, pts[:1]])
        fig.add_trace(go.Scatter3d(
            x=closed[:, 0], y=closed[:, 1], z=closed[:, 2], mode="lines",
            line=dict(color=color, width=2, dash="dot"), showlegend=False, hoverinfo="skip"))
    for pts, name, color, dash in curves:
        fig.add_trace(go.Scatter3d(
            x=pts[:, 0], y=pts[:, 1], z=pts[:, 2], mode="lines",
            line=dict(color=color, width=4, dash=dash), name=name, hoverinfo="skip"))
    for v in vectors:
        s, e = v["start"], v["end"]
        fig.add_trace(go.Scatter3d(
            x=[s[0], e[0]], y=[s[1], e[1]], z=[s[2], e[2]], mode="lines",
            line=dict(color=v["color"], width=7, dash=v["dash"]), name=v["name"],
            hovertemplate=f"{v['name']}<br>({e[0]:.3g}, {e[1]:.3g}, {e[2]:.3g})<extra></extra>"))
        d = e - s
        nd = np.linalg.norm(d)
        if nd > EPS:
            u = d / nd
            fig.add_trace(go.Cone(
                x=[e[0]], y=[e[1]], z=[e[2]], u=[u[0]], v=[u[1]], w=[u[2]],
                anchor="tip", sizemode="absolute", sizeref=L * 0.12, showscale=False,
                colorscale=[[0, v["color"]], [1, v["color"]]],
                showlegend=False, hoverinfo="skip"))
    ax = dict(range=[-L, L], showbackground=True, backgroundcolor="white",
              gridcolor="#d0d0d0", zerolinecolor="#444")
    fig.update_layout(
        height=560, margin=dict(l=0, r=0, t=0, b=0), paper_bgcolor="white",
        font=dict(color="#222"),
        scene=dict(xaxis=dict(title="x", **ax), yaxis=dict(title="y", **ax),
                   zaxis=dict(title="z", **ax), aspectmode="cube"),
        legend=dict(orientation="h", yanchor="top", y=-0.02, x=0))
    return fig


def draw(dim, vectors, polygons=(), curves=()):
    fig = plot_2d(vectors, polygons, curves) if dim == 2 else plot_3d(vectors, polygons, curves)
    st.plotly_chart(fig, theme=None)


# =====================================================================
# MENU 1: Vector Operations and Visualization
# =====================================================================
ADD = "Vector addition (a + b)"
SUB = "Vector subtraction (a − b)"
SCAL = "Scalar multiplication (k · a)"
DOT = "Dot product (a · b)"
CROSS = "Cross product (a × b) — 3D"
MAG = "Vector magnitude (|a|)"
ANGLE = "Angle between two vectors"
PROJ = "Vector projection (proj_b a)"
OPS = [ADD, SUB, SCAL, DOT, CROSS, MAG, ANGLE, PROJ]
TWO_VECTOR_OPS = {ADD, SUB, DOT, CROSS, ANGLE, PROJ}


def read_vec(name: str, dim: int, default) -> np.ndarray:
    st.markdown(f"**Vektor {name}**")
    cols = st.columns(dim)
    vals = [
        cols[i].number_input(f"{name}{'xyz'[i]}", value=float(default[i]),
                             step=0.5, key=f"vec_{name}_{i}")
        for i in range(dim)
    ]
    return np.array(vals, dtype=float)


def page_vectors():
    st.header("🧮 Vector Operations and Visualization")
    st.caption("Masukkan komponen vektor, pilih operasi, lalu lihat hasil hitung dan visualisasinya.")

    op = st.selectbox("Pilih operasi vektor", OPS)
    two = op in TWO_VECTOR_OPS

    if op == CROSS:
        dim = 3
        st.info("Cross product hanya terdefinisi untuk vektor **3D** (ℝ³).")
    else:
        dim = 3 if st.radio("Dimensi vektor", ["2D", "3D"], horizontal=True) == "3D" else 2

    left, right = st.columns([1, 1.5], gap="large")
    vecs, polys, curves = [], [], []

    with left:
        a = read_vec("a", dim, [3, 2, 1])
        b = read_vec("b", dim, [1, 4, 2]) if two else None
        k = None
        if op == SCAL:
            k = st.number_input("Skalar k", value=2.0, step=0.5)
        st.divider()
        st.subheader("Hasil")

        zero_msg = None

        if op == ADD:
            r = a + b
            st.latex(r"\vec{a}+\vec{b}=" + vec_tex(a) + "+" + vec_tex(b) + "=" + vec_tex(r))
            vecs = [V("a", a, BLUE), V("b", b, ORANGE),
                    V("b (ujung a)", b, ORANGE, start=a, dash="dash"),
                    V("a (ujung b)", a, BLUE, start=b, dash="dash"),
                    V("a + b", r, GREEN)]
            polys = [(np.array([np.zeros(dim), a, r, b]), "Jajargenjang", GRAY)]
            st.caption("Metode jajargenjang / ujung-ke-pangkal.")

        elif op == SUB:
            r = a - b
            st.latex(r"\vec{a}-\vec{b}=" + vec_tex(a) + "-" + vec_tex(b) + "=" + vec_tex(r))
            vecs = [V("a", a, BLUE), V("b", b, ORANGE), V("a − b", r, GREEN),
                    V("a − b (dari ujung b ke ujung a)", r, GREEN, start=b, dash="dash")]
            st.caption("a − b adalah vektor dari ujung b menuju ujung a.")

        elif op == SCAL:
            r = k * a
            st.latex(r"k\vec{a}=" + num(k) + vec_tex(a) + "=" + vec_tex(r))
            vecs = [V("a", a, BLUE), V(f"{num(k)}·a", r, GREEN)]
            if abs(k) < EPS:
                st.caption("k = 0 menghasilkan vektor nol.")
            else:
                arah = "searah" if k > 0 else "berlawanan arah"
                skala = "diperpanjang" if abs(k) > 1 else ("diperpendek" if abs(k) < 1 else "sama panjang")
                st.caption(f"Hasil {arah} dengan a dan {skala} (faktor |k| = {num(abs(k))}).")

        elif op == DOT:
            d = float(a @ b)
            steps = " + ".join(f"({num(x)})({num(y)})" for x, y in zip(a, b))
            st.latex(r"\vec{a}\cdot\vec{b}=" + steps + "=" + num(d))
            st.metric("a · b", num(d))
            if abs(d) < 1e-9:
                st.caption("Hasil = 0 → kedua vektor **saling tegak lurus** (ortogonal).")
            elif d > 0:
                st.caption("Hasil > 0 → sudut antar vektor **lancip** (< 90°).")
            else:
                st.caption("Hasil < 0 → sudut antar vektor **tumpul** (> 90°).")
            vecs = [V("a", a, BLUE), V("b", b, ORANGE)]
            if np.linalg.norm(b) > EPS:
                proj = (d / float(b @ b)) * b
                vecs.append(V("proyeksi a pada b", proj, PURPLE, dash="dash"))
                arc = angle_arc(a, b, 0.3 * min(np.linalg.norm(a), np.linalg.norm(b)))
                if arc is not None:
                    curves = [(arc, "sudut θ", RED, "solid")]

        elif op == CROSS:
            r = np.cross(a, b)
            rows = [r"\mathbf{i}&\mathbf{j}&\mathbf{k}",
                    " & ".join(num(x) for x in a), " & ".join(num(x) for x in b)]
            det = r"\begin{vmatrix}" + r"\\".join(rows) + r"\end{vmatrix}"
            st.latex(r"\vec{a}\times\vec{b}=" + det + "=" + vec_tex(r))
            c1, c2 = st.columns(2)
            c1.metric("|a × b| (luas jajargenjang)", num(np.linalg.norm(r)))
            c2.metric("Cek (a×b)·a ; (a×b)·b", f"{num(r @ a)} ; {num(r @ b)}")
            if np.linalg.norm(r) < EPS:
                st.caption("Hasil vektor nol → a dan b **sejajar** (atau salah satunya vektor nol).")
            else:
                st.caption("a × b tegak lurus terhadap a dan b (aturan tangan kanan).")
            vecs = [V("a", a, BLUE), V("b", b, ORANGE), V("a × b", r, GREEN)]
            polys = [(np.array([np.zeros(3), a, a + b, b]), "Jajargenjang (a, b)", GRAY)]

        elif op == MAG:
            m = float(np.linalg.norm(a))
            inside = " + ".join(f"({num(x)})^2" for x in a)
            st.latex(r"\|\vec{a}\|=\sqrt{" + inside + "}=" + num(m))
            st.metric("|a|", num(m))
            vecs = [V("a", a, BLUE)]
            if m > EPS:
                u = a / m
                st.latex(r"\hat{a}=\frac{\vec{a}}{\|\vec{a}\|}=" + vec_tex(u))
                vecs.append(V("vektor satuan â", u, GREEN, dash="dash"))
                if dim == 2:
                    t = np.linspace(0, 2 * math.pi, 200)
                    circle = np.column_stack([m * np.cos(t), m * np.sin(t)])
                    curves = [(circle, "lingkaran jari-jari |a|", GRAY, "dot")]
            else:
                st.caption("a adalah vektor nol, sehingga vektor satuan tidak terdefinisi.")

        elif op == ANGLE:
            na, nb = float(np.linalg.norm(a)), float(np.linalg.norm(b))
            vecs = [V("a", a, BLUE), V("b", b, ORANGE)]
            if na < EPS or nb < EPS:
                zero_msg = "Sudut tidak terdefinisi jika salah satu vektor adalah vektor nol."
            else:
                d = float(a @ b)
                cos_t = float(np.clip(d / (na * nb), -1.0, 1.0))
                theta = math.acos(cos_t)
                st.latex(r"\cos\theta=\frac{\vec{a}\cdot\vec{b}}{\|\vec{a}\|\,\|\vec{b}\|}=\frac{"
                         + num(d) + "}{" + num(na) + r"\cdot " + num(nb) + "}=" + f"{cos_t:.4f}")
                st.latex(r"\theta=\arccos(" + f"{cos_t:.4f}" + ")=" + f"{math.degrees(theta):.2f}^\\circ")
                c1, c2 = st.columns(2)
                c1.metric("θ (derajat)", f"{math.degrees(theta):.2f}°")
                c2.metric("θ (radian)", f"{theta:.4f}")
                arc = angle_arc(a, b, 0.35 * min(na, nb))
                if arc is not None:
                    curves = [(arc, "sudut θ", RED, "solid")]

        elif op == PROJ:
            vecs = [V("a", a, BLUE), V("b", b, ORANGE)]
            bb = float(b @ b)
            if bb < EPS:
                zero_msg = "Proyeksi pada vektor nol tidak terdefinisi."
            else:
                d = float(a @ b)
                proj = (d / bb) * b
                perp = a - proj
                st.latex(r"\mathrm{proj}_{\vec{b}}\vec{a}=\frac{\vec{a}\cdot\vec{b}}{\vec{b}\cdot\vec{b}}\,\vec{b}=\frac{"
                         + num(d) + "}{" + num(bb) + "}" + vec_tex(b) + "=" + vec_tex(proj))
                st.metric("Komponen skalar (a · b)/|b|", num(d / math.sqrt(bb)))
                st.latex(r"\vec{a}_{\perp}=\vec{a}-\mathrm{proj}_{\vec{b}}\vec{a}=" + vec_tex(perp))
                vecs += [V("proj_b(a)", proj, GREEN),
                         V("komponen tegak lurus (a − proj)", perp, RED, start=proj, dash="dash")]

        if zero_msg:
            st.warning(zero_msg)

    with right:
        st.subheader("Visualisasi " + ("2D" if dim == 2 else "3D"))
        draw(dim, vecs, polys, curves)
        if dim == 3:
            st.caption("Tip: putar, zoom, dan geser grafik dengan mouse / sentuhan.")


# =====================================================================
# MENU 2: Geometric Transformations
# =====================================================================
def make_sample_image(w: int = 420, h: int = 300) -> Image.Image:
    x = np.linspace(0, 1, w)[None, :]
    y = np.linspace(0, 1, h)[:, None]
    R = np.broadcast_to(70 + 150 * x, (h, w))
    G = np.broadcast_to(110 + 110 * y, (h, w))
    B = np.broadcast_to(220 - 120 * x, (h, w))
    img = Image.fromarray(np.dstack([R, G, B]).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(img)
    d.rectangle([150, 50, 195, 250], fill="white")   # huruf F (tidak simetris)
    d.rectangle([150, 50, 320, 95], fill="white")
    d.rectangle([150, 130, 280, 170], fill="white")
    d.ellipse([15, 15, 50, 50], fill="#d62728")      # penanda pojok kiri-atas
    d.rectangle([0, 0, w - 1, h - 1], outline="black", width=3)
    d.text((20, h - 25), "Gambar contoh", fill="white")
    return img


def build_transform(kind: str, w: int, h: int):
    """Render parameter controls. Returns (M 3x3, params dict, symbolic LaTeX)."""
    if kind == "Rotation":
        ang = st.slider("Sudut rotasi θ (derajat, berlawanan arah jarum jam)", -360, 360, 45)
        t = math.radians(ang)
        c, s = math.cos(t), math.sin(t)
        M = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
        sym = r"\begin{bmatrix}\cos\theta&-\sin\theta&0\\ \sin\theta&\cos\theta&0\\0&0&1\end{bmatrix}"
        return M, {"Sudut θ": f"{ang}°"}, sym

    if kind == "Scaling":
        uniform = st.checkbox("Skala seragam (sx = sy)", value=True)
        sx = st.slider("Faktor skala sx", 0.1, 3.0, 1.5, 0.1)
        sy = sx if uniform else st.slider("Faktor skala sy", 0.1, 3.0, 1.0, 0.1)
        M = np.array([[sx, 0, 0], [0, sy, 0], [0, 0, 1]])
        sym = r"\begin{bmatrix}s_x&0&0\\0&s_y&0\\0&0&1\end{bmatrix}"
        return M, {"sx": sx, "sy": sy}, sym

    if kind == "Reflection":
        opts = {
            "Terhadap sumbu-x (y → −y)": (np.array([[1, 0], [0, -1]]), r"\begin{bmatrix}1&0&0\\0&-1&0\\0&0&1\end{bmatrix}"),
            "Terhadap sumbu-y (x → −x)": (np.array([[-1, 0], [0, 1]]), r"\begin{bmatrix}-1&0&0\\0&1&0\\0&0&1\end{bmatrix}"),
            "Terhadap garis y = x": (np.array([[0, 1], [1, 0]]), r"\begin{bmatrix}0&1&0\\1&0&0\\0&0&1\end{bmatrix}"),
            "Terhadap garis y = −x": (np.array([[0, -1], [-1, 0]]), r"\begin{bmatrix}0&-1&0\\-1&0&0\\0&0&1\end{bmatrix}"),
            "Terhadap titik asal (pusat gambar)": (np.array([[-1, 0], [0, -1]]), r"\begin{bmatrix}-1&0&0\\0&-1&0\\0&0&1\end{bmatrix}"),
            "Terhadap garis dengan sudut α (melalui pusat)": (None, r"\begin{bmatrix}\cos2\alpha&\sin2\alpha&0\\ \sin2\alpha&-\cos2\alpha&0\\0&0&1\end{bmatrix}"),
        }
        choice = st.selectbox("Jenis refleksi", list(opts))
        lin, sym = opts[choice]
        params = {"Jenis": choice}
        if lin is None:
            alpha = st.slider("Sudut garis α (derajat)", -180, 180, 30)
            t = math.radians(2 * alpha)
            lin = np.array([[math.cos(t), math.sin(t)], [math.sin(t), -math.cos(t)]])
            params["α"] = f"{alpha}°"
        M = np.eye(3)
        M[:2, :2] = lin
        return M, params, sym

    if kind == "Shearing":
        mode = st.radio("Arah shear", ["Horizontal (x' = x + kx·y)", "Vertikal (y' = y + ky·x)", "Keduanya"])
        kx = ky = 0.0
        if mode.startswith("Horizontal") or mode == "Keduanya":
            kx = st.slider("Faktor shear horizontal kx", -1.5, 1.5, 0.5, 0.05)
        if mode.startswith("Vertikal") or mode == "Keduanya":
            ky = st.slider("Faktor shear vertikal ky", -1.5, 1.5, 0.5, 0.05)
        M = np.array([[1, kx, 0], [ky, 1, 0], [0, 0, 1]])
        sym = r"\begin{bmatrix}1&k_x&0\\k_y&1&0\\0&0&1\end{bmatrix}"
        return M, {"kx": kx, "ky": ky}, sym

    # Translation
    tx = st.slider("Translasi tx (piksel, + ke kanan)", -w, w, 50, 5)
    ty = st.slider("Translasi ty (piksel, + ke atas)", -h, h, 30, 5)
    M = np.array([[1, 0, tx], [0, 1, ty], [0, 0, 1]], dtype=float)
    sym = r"\begin{bmatrix}1&0&t_x\\0&1&t_y\\0&0&1\end{bmatrix}"
    return M, {"tx": tx, "ty": ty}, sym


def corners_math(w, h):
    """Image corners in math coordinates (origin = image center, y up)."""
    return np.array([[-w / 2, -h / 2, 1], [w / 2, -h / 2, 1],
                     [w / 2, h / 2, 1], [-w / 2, h / 2, 1]], dtype=float).T


def apply_transform(img: Image.Image, M: np.ndarray, max_side: int = 3000) -> Image.Image:
    """Warp image with homogeneous matrix M (origin at image center, y up)."""
    w, h = img.size
    tc = M @ corners_math(w, h)
    W = int(min(max(math.ceil(2 * np.max(np.abs(tc[0]))), 1), max_side))
    H = int(min(max(math.ceil(2 * np.max(np.abs(tc[1]))), 1), max_side))
    cx, cy, cxo, cyo = w / 2, h / 2, W / 2, H / 2
    p2m_out = np.array([[1, 0, -cxo], [0, -1, cyo], [0, 0, 1]], dtype=float)
    m2p_in = np.array([[1, 0, cx], [0, -1, cy], [0, 0, 1]], dtype=float)
    A = m2p_in @ np.linalg.inv(M) @ p2m_out
    coeffs = (A[0, 0], A[0, 1], A[0, 2], A[1, 0], A[1, 1], A[1, 2])
    return img.transform((W, H), Image.Transform.AFFINE, coeffs,
                         resample=Image.Resampling.BILINEAR, fillcolor=(0, 0, 0, 0))


def page_transformations():
    st.header("🖼️ Geometric Transformations")
    st.caption("Unggah gambar, pilih transformasi, atur parameternya, dan lihat matriks transformasinya.")

    up = st.file_uploader("Unggah gambar (PNG / JPG / JPEG / WEBP / BMP)",
                          type=["png", "jpg", "jpeg", "webp", "bmp"])
    if up is not None:
        try:
            img = ImageOps.exif_transpose(Image.open(up)).convert("RGBA")
            img.thumbnail((700, 700))
        except Exception:
            st.error("Gambar tidak dapat dibaca. Coba file lain.")
            return
    else:
        img = make_sample_image()
        st.info("Belum ada gambar diunggah — memakai gambar contoh (huruf F agar efek refleksi/rotasi terlihat jelas).")
    w, h = img.size

    kind = st.selectbox("Pilih transformasi", ["Rotation", "Scaling", "Reflection", "Shearing", "Translation"])

    ctrl, info = st.columns([1, 1.3], gap="large")
    with ctrl:
        st.subheader("Parameter")
        M, params, sym = build_transform(kind, w, h)
        bg_transparent = st.checkbox("Latar transparan", value=False)
        bg = None if bg_transparent else st.color_picker("Warna latar hasil", "#FFFFFF")

    with info:
        st.subheader("Matriks transformasi")
        st.markdown("**Parameter:** " + ", ".join(
            f"{k} = {num(v) if isinstance(v, (int, float, np.floating)) else v}" for k, v in params.items()))
        st.latex(r"M_{\text{simbolik}}=" + sym)
        st.latex(r"M=" + mat_tex(M))
        st.latex(r"\begin{bmatrix}x'\\y'\\1\end{bmatrix}=M\begin{bmatrix}x\\y\\1\end{bmatrix}")
        det = float(np.linalg.det(M[:2, :2]))
        st.caption(f"det(bagian linear 2×2) = {num(det)} → faktor perubahan luas; "
                   "bernilai negatif jika orientasi terbalik (refleksi). "
                   "Transformasi dilakukan relatif terhadap pusat gambar, sumbu y positif ke atas.")

    st.divider()
    if abs(det) < 1e-6:
        st.error("Matriks singular (determinan ≈ 0), gambar tidak dapat ditransformasikan. Ubah parameter.")
        return

    out = apply_transform(img, M)
    if bg is not None:
        base = Image.new("RGBA", out.size, bg)
        base.alpha_composite(out)
        out = base
    buf = io.BytesIO()
    out.save(buf, format="PNG")

    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Gambar asli")
        st.image(img, caption=f"{w} × {h} px")
    with c2:
        st.subheader("Gambar hasil transformasi")
        st.image(out, caption=f"{out.size[0]} × {out.size[1]} px")
        st.download_button("⬇️ Unduh gambar hasil (PNG)", data=buf.getvalue(),
                           file_name="transformed.png", mime="image/png")

    with st.expander("Lihat efek matriks pada bingkai gambar (koordinat)"):
        orig = corners_math(w, h)[:2].T
        new = (M @ corners_math(w, h))[:2].T
        st.plotly_chart(plot_2d([], [(orig, "Bingkai asli", BLUE), (new, "Bingkai hasil", RED)]), theme=None)


# =====================================================================
# Main
# =====================================================================
def main():
    apply_pastel_theme()
    if "menu_choice" not in st.session_state:
        st.session_state["menu_choice"] = MENU_COVER

    st.sidebar.title("📐 Linear Algebra")
    st.sidebar.caption("Final Project — Interactive Web Application")
    menu = st.sidebar.radio("Menu", MENU_OPTIONS, key="menu_choice")
    st.sidebar.markdown("---")
    st.sidebar.caption("Dibuat dengan Python + Streamlit + NumPy + Plotly + Pillow.")

    if menu == MENU_COVER:
        page_cover()
    elif menu == MENU_VECTORS:
        page_vectors()
    else:
        page_transformations()


main()
