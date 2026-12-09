import html as _html
import io
import re

import numpy as np
import pandas as pd
import altair as alt
import streamlit as st

# ------------------------------------------------------------------
# 1. Page config
# ------------------------------------------------------------------
st.set_page_config(
    page_title="Data ETL & Converter Pro",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ------------------------------------------------------------------
# 2. Styling
# ------------------------------------------------------------------
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

:root {
    --bg:#0b1220; --panel:#131f36; --panel2:#182741; --line:#26364f; --line2:#33476a;
    --text:#e6edf8; --muted:#8fa1bd;
    --primary:#3b82f6; --primary-d:#2563eb; --teal:#14b8a6; --amber:#f59e0b; --violet:#8b5cf6;
    --glass:#131f36; --glass-line:#26364f;
}

html, body, .stApp { font-family:'Inter',system-ui,sans-serif; color:var(--text); }
.stApp {
    background:
        radial-gradient(circle at 12% 0%, rgba(59,130,246,.14) 0, transparent 34rem),
        radial-gradient(circle at 100% 100%, rgba(20,184,166,.07) 0, transparent 30rem),
        linear-gradient(180deg,#0b1220 0%,#0d1730 100%);
    background-attachment: fixed;
}
.main .block-container { max-width:1400px; padding:2rem 3.5rem 5rem; }
header[data-testid="stHeader"] { background:transparent; }
h1, h2, h3, h4 { letter-spacing:-.01em; }

/* Sidebar */
[data-testid="stSidebar"] { background:#09111f; border-right:1px solid var(--line); }
[data-testid="stSidebar"] * { color:var(--text); }

/* Hero */
.hero {
    border-radius:18px; padding:2.1rem 2.4rem; margin-bottom:1.2rem;
    background:linear-gradient(135deg,#10234a 0%,#17408a 55%,#1b57b8 100%);
    border:1px solid rgba(147,181,255,.25); box-shadow:0 18px 44px rgba(3,10,30,.45);
}
.hero h1 { margin:0; font-size:2.35rem; font-weight:700; letter-spacing:-.02em; color:#fff; }
.hero h1 span { color:#9cc3ff; }
.hero p { margin:.6rem 0 0; color:#c9dbf7; max-width:640px; line-height:1.55; }
.eyebrow { color:#9cc3ff; font:600 .72rem 'Inter',sans-serif; letter-spacing:.18em; text-transform:uppercase; margin-bottom:.8rem; }
.chips { margin-top:1.1rem; }
.chip { display:inline-block; margin:0 .4rem .4rem 0; padding:.26rem .75rem; border-radius:999px; font-size:.74rem; font-weight:500;
        background:rgba(255,255,255,.1); border:1px solid rgba(255,255,255,.2); color:#e6efff; }

/* Step rail */
.step-rail { display:flex; gap:.7rem; margin:.4rem 0 1.6rem; overflow-x:auto; }
.step { background:var(--panel); border:1px solid var(--line); border-radius:999px; padding:.55rem 1rem; color:var(--muted); font-size:.82rem; white-space:nowrap; }
.step.done { color:var(--teal); border-color:rgba(20,184,166,.5); }
.step.active { background:var(--primary-d); border-color:var(--primary); color:#fff; font-weight:600; box-shadow:0 6px 18px rgba(37,99,235,.4); }

[class*="st-key-stepon_"] button, [class*="st-key-stepoff_"] button, [class*="st-key-stepdone_"] button {
    border-radius:999px !important; padding:.55rem 1rem !important; font-size:.86rem !important; box-shadow:none !important;
    white-space:nowrap; transition:transform .15s, border-color .15s;
}
[class*="st-key-stepoff_"] button { background:var(--panel) !important; color:var(--muted) !important; border:1px solid var(--line) !important; font-weight:500 !important; }
[class*="st-key-stepdone_"] button { background:var(--panel) !important; color:var(--teal) !important; border:1px solid rgba(20,184,166,.5) !important; font-weight:500 !important; }
[class*="st-key-stepon_"] button { background:var(--primary-d) !important; color:#fff !important; border:1px solid var(--primary) !important;
    font-weight:600 !important; box-shadow:0 6px 18px rgba(37,99,235,.4) !important; }
[class*="st-key-stepoff_"] button:hover, [class*="st-key-stepdone_"] button:hover { border-color:var(--primary) !important; color:var(--text) !important; transform:translateY(-2px); }
html { scroll-behavior:smooth; }
.section-title { scroll-margin-top:1.5rem; }

/* Section titles */
.section-title { margin:1.6rem 0 1rem; padding-left:.9rem; border-left:4px solid var(--primary); font-weight:700; letter-spacing:-.01em; }

/* Metric cards */
[data-testid="stMetric"] {
    background:var(--panel); border:1px solid var(--line); border-radius:14px; padding:1rem 1.2rem;
    box-shadow:0 8px 24px rgba(3,10,30,.28); transition:transform .2s, border-color .2s;
}
[data-testid="stMetric"]:hover { transform:translateY(-2px); border-color:var(--primary); }
[data-testid="stMetricLabel"] { color:var(--muted); }
[data-testid="stMetricValue"] { color:#fff; font-weight:700; font-variant-numeric:tabular-nums; }

/* Uploader */
[data-testid="stFileUploader"] {
    background:var(--panel); border:2px dashed rgba(59,130,246,.65); border-radius:16px; padding:.8rem;
    transition:border-color .2s, background .2s;
}
[data-testid="stFileUploader"]:hover { border-color:#7fb0ff; background:var(--panel2); }

/* Tabs */
.stTabs [data-baseweb="tab-list"] { gap:.4rem; background:var(--panel); padding:.35rem; border-radius:12px; border:1px solid var(--line); }
.stTabs [data-baseweb="tab"] { border-radius:9px; padding:.5rem 1rem; color:var(--muted); }
.stTabs [aria-selected="true"] { background:var(--primary-d); color:#fff !important; font-weight:600; }
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"] { display:none; }

/* Buttons */
.stButton button, .stDownloadButton button {
    background:var(--primary-d); color:#fff; border:1px solid var(--primary); border-radius:10px;
    font-weight:600; padding:.6rem 1.2rem; box-shadow:0 4px 14px rgba(37,99,235,.28); transition:all .15s;
}
.stButton button:hover, .stDownloadButton button:hover {
    background:var(--primary); color:#fff; border-color:#7fb0ff; transform:translateY(-1px); box-shadow:0 8px 20px rgba(59,130,246,.35);
}

/* Export cards */
.export-card { background:var(--panel); border:1px solid var(--line); border-radius:14px; padding:1.1rem 1.3rem; height:100%; }
.export-card h4 { margin:0 0 .25rem; font-size:1.05rem; }
.export-card p { margin:0; color:var(--muted); font-size:.82rem; }

/* Quality score */
.score-wrap { background:var(--panel); border:1px solid var(--line); border-radius:14px; padding:1rem 1.3rem; }
.score-top { display:flex; justify-content:space-between; font-size:.85rem; color:var(--muted); margin-bottom:.5rem; }
.score-top b { color:#fff; font-size:1.1rem; font-variant-numeric:tabular-nums; }
.bar { height:10px; border-radius:99px; background:var(--line); overflow:hidden; }
.bar > div { height:100%; border-radius:99px; background:linear-gradient(90deg,var(--teal),var(--primary)); }

/* Dashboard */
.kpi-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(190px,1fr)); gap:1rem; margin:.6rem 0 1.2rem; }
.kpi { position:relative; overflow:hidden; background:var(--panel); border:1px solid var(--line); border-radius:14px;
       padding:1.1rem 1.3rem; box-shadow:0 8px 24px rgba(3,10,30,.28); border-top:3px solid var(--accent,#3b82f6); }
.kpi-l { color:var(--muted); font-size:.78rem; letter-spacing:.05em; text-transform:uppercase; font-weight:500; }
.kpi-v { font-size:1.9rem; font-weight:700; color:#fff; margin:.3rem 0 .15rem; font-variant-numeric:tabular-nums; }
.kpi-s { color:var(--muted); font-size:.78rem; }
.insight { background:var(--panel); border:1px solid var(--line); border-left:4px solid var(--teal); border-radius:12px; padding:.9rem 1.3rem; margin-bottom:1.1rem; }
.insight ul { margin:.4rem 0 0; padding-left:1.2rem; }
.insight li { margin:.2rem 0; color:#cfdcf2; }
.chart-title { font-weight:600; margin:.4rem 0 .2rem; color:#e6edf8; }

/* Dataframes & expanders */
[data-testid="stDataFrame"] { border:1px solid var(--line); border-radius:12px; overflow:hidden; }
[data-testid="stExpander"] { background:var(--panel); border:1px solid var(--line); border-radius:12px; }
hr { border-color:var(--line); }
</style>
""",
    unsafe_allow_html=True,
)


# ------------------------------------------------------------------
# 3. Helpers
# ------------------------------------------------------------------
STEP_LABELS = ["01  Upload", "02  Inspect & Profile", "03  Clean & Transform", "04  Export", "05  Dashboard"]


def render_header(step: int, enabled: bool = True):
    st.markdown(
        """
<div class="hero">
    <div class="eyebrow">Data workbench / v7 · professional theme</div>
    <h1>⚡ Data ETL &amp; <span>Converter</span> Pro</h1>
    <p>Upload, profile, clean and convert your datasets into CSV, Excel, JSON, HTML or a Python script — in seconds.</p>
    <div class="chips"><span class="chip">CSV</span><span class="chip">Excel</span><span class="chip">JSON</span><span class="chip">HTML</span><span class="chip">Python</span></div>
</div>
""",
        unsafe_allow_html=True,
    )
    cols = st.columns(5)
    for i, label in enumerate(STEP_LABELS, start=1):
        state = "on" if i == step else ("done" if i < step else "off")
        with cols[i - 1]:
            with st.container(key=f"step{state}_{i}"):
                if st.button(label, key=f"stepbtn_{i}", use_container_width=True, disabled=not enabled):
                    st.session_state["page"] = i
                    st.rerun()
    st.write("")


def go_next(label: str, target: int):
    if st.button(label, key=f"next_{target}", type="primary"):
        st.session_state["page"] = target
        st.rerun()


def section(title: str, anchor: str = ""):
    st.markdown(f"<h3 class='section-title' id='{anchor}'>{title}</h3>", unsafe_allow_html=True)


PALETTE = ["#3b82f6", "#14b8a6", "#f59e0b", "#8b5cf6", "#ec4899", "#64748b"]


def _fmt(v) -> str:
    if v is None or pd.isna(v):
        return "–"
    a = abs(float(v))
    for lim, suf in ((1e9, "B"), (1e6, "M"), (1e3, "K")):
        if a >= lim:
            return f"{float(v) / lim:.1f}{suf}"
    return f"{float(v):,.0f}" if float(v).is_integer() else f"{float(v):,.2f}"


def _is_id_like(frame: pd.DataFrame, c: str) -> bool:
    """True for ID columns: named *id, or whole numbers that are almost all different (1, 2, 3 ...)."""
    s = frame[c].dropna()
    if s.empty:
        return False
    if re.search(r"(^|[_\s])id$", str(c).lower()):
        return True
    if not pd.api.types.is_numeric_dtype(s):
        return False
    whole = bool((s % 1 == 0).all())
    return whole and s.nunique() >= 0.95 * len(s) and len(s) > 20


def _lum(hex_color: str) -> float:
    """Brightness 0..1 of a #rrggbb colour (used to know if a theme is dark or light)."""
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return (0.299 * r + 0.587 * g + 0.114 * b) / 255


def _style(chart, height: int = 300):
    dark = _lum(theme["bg"]) < 0.5
    grid = "#ffffff14" if dark else "#00000018"
    axis_line = "#ffffff33" if dark else "#00000040"
    return (
        chart.properties(height=height, background="transparent")
        .configure_view(strokeWidth=0)
        .configure_axis(labelColor=theme["muted"], titleColor=theme["muted"], gridColor=grid, domainColor=axis_line, tickColor=axis_line)
        .configure_legend(labelColor=theme["text"], titleColor=theme["muted"])
    )


def _alt_show(chart, **kw):
    """Show an Altair chart with OUR theme colours only (never Streamlit's own light/dark colours)."""
    kw.setdefault("use_container_width", True)
    st.altair_chart(chart, theme=None, **kw)


def render_dashboard(data: pd.DataFrame, preview_rows: int = 50):
    """Auto-built dashboard: KPI cards, insights, 4 charts, filters and a data table."""
    alt.data_transformers.disable_max_rows()
    section("📊 5. Dashboard", "dashboard")
    df = data.copy()
    if df.empty:
        st.warning("There is no data to show. Upload a file in step 01 first.")
        return

    # Treat text columns that look like dates as dates
    for c in df.select_dtypes(include=["object", "string"]).columns:
        if re.search(r"date|time|month", str(c).lower()):
            parsed = pd.to_datetime(df[c], errors="coerce")
            if parsed.notna().mean() >= 0.9:
                df[c] = parsed
    date_cols = [c for c in df.columns if pd.api.types.is_datetime64_any_dtype(df[c])]
    num_all = df.select_dtypes(include="number").columns.tolist()
    metrics = [c for c in num_all if not _is_id_like(df, c)] or num_all
    cats = [
        c for c in df.columns
        if c not in date_cols and c not in num_all and 2 <= df[c].nunique() <= 40
    ]
    cats += [c for c in num_all if c not in metrics and 2 <= df[c].nunique() <= 40]

    # ---- Customize & filter ----
    with st.expander("🎛️ Customize & filter", expanded=False):
        kpi_cols = st.multiselect("KPI cards (totals of these columns)", metrics, default=metrics[:3], key="dash_kpi")
        fcols = st.multiselect("Filter by", cats, key="dash_fcols")
        for c in fcols:
            opts = sorted(df[c].dropna().astype(str).unique())
            chosen = st.multiselect(str(c), opts, default=opts, key=f"dash_f_{c}")
            df = df[df[c].astype(str).isin(chosen)]
        if date_cols and df[date_cols[0]].notna().any():
            dc0 = date_cols[0]
            lo, hi = df[dc0].min().date(), df[dc0].max().date()
            if lo < hi:
                rng = st.date_input(f"{dc0} range", (lo, hi), min_value=lo, max_value=hi, key="dash_range")
                if isinstance(rng, (tuple, list)) and len(rng) == 2:
                    df = df[(df[dc0].dt.date >= rng[0]) & (df[dc0].dt.date <= rng[1])]
    if df.empty:
        st.warning("No rows match these filters. Widen the filters above.")
        return

    # ---- Pickers ----
    s1, s2, s3, s4, s5 = st.columns(5)
    metric = s1.selectbox("Main metric", metrics, key="dash_metric") if metrics else None
    agg = s2.selectbox("Combine by", ["sum", "mean", "median", "max", "min", "count"], key="dash_agg")
    cat = s3.selectbox("Group by", cats, key="dash_cat") if cats else None
    cat2_opts = [c for c in cats if c != cat] or cats
    cat2 = s4.selectbox("Share of", cat2_opts, key="dash_cat2") if cat2_opts else None
    dcol = s5.selectbox("Date column", date_cols, key="dash_date") if date_cols else None

    use_count = metric is None or agg == "count"
    mtitle = "rows" if use_count else f"{agg} of {metric}"

    def agg_by(key):
        g = df.groupby(key, dropna=True).size() if use_count else df.groupby(key, dropna=True)[metric].agg(agg)
        g = g.rename("value").reset_index()
        g.columns = ["label", "value"]
        g["label"] = g["label"].astype(str)
        return g.dropna(subset=["value"])

    # ---- KPI cards ----
    cards = [("Rows in view", f"{len(df):,}", f"of {len(data):,} total")]
    for c in kpi_cols[:4]:
        cards.append((str(c), _fmt(df[c].sum()), f"average {_fmt(df[c].mean())}"))
    st.markdown(
        '<div class="kpi-grid">'
        + "".join(
            f'<div class="kpi" style="--accent:{PALETTE[i % len(PALETTE)]}"><div class="kpi-l">{_html.escape(l)}</div>'
            f'<div class="kpi-v">{v}</div><div class="kpi-s">{_html.escape(sub)}</div></div>'
            for i, (l, v, sub) in enumerate(cards)
        )
        + "</div>",
        unsafe_allow_html=True,
    )

    # ---- Data for charts ----
    g_cat = agg_by(cat) if cat else None
    trend = None
    if dcol and df[dcol].notna().any():
        t = df.dropna(subset=[dcol]).set_index(dcol).sort_index()
        span = (t.index.max() - t.index.min()).days
        freq = "MS" if span > 180 else "D"
        s = t.resample(freq).size() if use_count else t[metric].resample(freq).agg(agg)
        trend = s.rename("value").reset_index()
        trend.columns = ["period", "value"]
        trend = trend.dropna(subset=["value"])

    # ---- Insights ----
    notes = []
    if g_cat is not None and not g_cat.empty:
        top = g_cat.loc[g_cat["value"].idxmax()]
        if agg in ("sum", "count") or use_count:
            total = g_cat["value"].sum()
            share = f", {top['value'] / total * 100:.0f}% of the total" if total > 0 else ""
            notes.append(f"<b>{_html.escape(top['label'])}</b> leads {_html.escape(str(cat))} ({_html.escape(mtitle)}: {_fmt(top['value'])}{share}).")
        else:
            notes.append(f"<b>{_html.escape(top['label'])}</b> has the highest {_html.escape(mtitle)} in {_html.escape(str(cat))}: {_fmt(top['value'])}.")
        if len(g_cat) > 1:
            low = g_cat.loc[g_cat["value"].idxmin()]
            notes.append(f"<b>{_html.escape(low['label'])}</b> is the lowest at {_fmt(low['value'])}.")
    if trend is not None and len(trend) >= 2 and trend["value"].iloc[-2]:
        prev, last = float(trend["value"].iloc[-2]), float(trend["value"].iloc[-1])
        change = (last - prev) / abs(prev) * 100
        notes.append(f"Latest period is {'up' if change >= 0 else 'down'} <b>{abs(change):.0f}%</b> versus the one before.")
    if notes:
        st.markdown('<div class="insight"><b>💡 Quick insights</b><ul>' + "".join(f"<li>{n}</li>" for n in notes) + "</ul></div>", unsafe_allow_html=True)

    # ---- Charts ----
    left, right = st.columns([1.35, 1])
    with left:
        st.markdown(f"<div class='chart-title'>📈 {mtitle.capitalize()} over time</div>", unsafe_allow_html=True)
        if trend is not None and not trend.empty:
            ch = alt.Chart(trend).mark_area(
                color=PALETTE[0], opacity=0.28, line={"color": "#3b82f6", "strokeWidth": 2}, point={"color": "#3b82f6", "size": 40}
            ).encode(
                x=alt.X("period:T", title=None),
                y=alt.Y("value:Q", title=mtitle),
                tooltip=[alt.Tooltip("period:T", title="Period"), alt.Tooltip("value:Q", title=mtitle, format=",.2f")],
            )
            _alt_show(_style(ch), use_container_width=True)
        else:
            st.info("This file has no date column, so there is no trend chart. Everything else works.")
    with right:
        st.markdown(f"<div class='chart-title'>🏆 Top {cat or 'groups'} by {mtitle}</div>", unsafe_allow_html=True)
        if g_cat is not None and not g_cat.empty:
            top10 = g_cat.nlargest(10, "value")
            ch = alt.Chart(top10).mark_bar(color=PALETTE[0], cornerRadiusEnd=4).encode(
                y=alt.Y("label:N", sort="-x", title=None),
                x=alt.X("value:Q", title=mtitle),
                tooltip=[alt.Tooltip("label:N", title=str(cat)), alt.Tooltip("value:Q", title=mtitle, format=",.2f")],
            )
            _alt_show(_style(ch), use_container_width=True)
        else:
            st.info("No text column with a small number of groups was found for this chart.")

    left2, right2 = st.columns([1, 1.35])
    with left2:
        st.markdown(f"<div class='chart-title'>🍩 Share of {cat2 or 'groups'}</div>", unsafe_allow_html=True)
        if cat2:
            g2 = (df.groupby(cat2, dropna=True).size() if use_count else df.groupby(cat2, dropna=True)[metric].sum())
            g2 = g2.rename("value").reset_index()
            g2.columns = ["label", "value"]
            g2["label"] = g2["label"].astype(str)
            g2 = g2[g2["value"] > 0].sort_values("value", ascending=False)
            if len(g2) > 6:
                other = g2.iloc[5:]["value"].sum()
                g2 = pd.concat([g2.iloc[:5], pd.DataFrame({"label": ["Other"], "value": [other]})], ignore_index=True)
            if not g2.empty:
                ch = alt.Chart(g2).mark_arc(innerRadius=62, stroke=theme["panel"]).encode(
                    theta=alt.Theta("value:Q"),
                    color=alt.Color("label:N", scale=alt.Scale(range=PALETTE), legend=alt.Legend(title=None, orient="bottom")),
                    tooltip=[alt.Tooltip("label:N", title=str(cat2)), alt.Tooltip("value:Q", title="total", format=",.2f")],
                )
                _alt_show(_style(ch, 320), use_container_width=True)
            else:
                st.info("Nothing positive to show as a share.")
        else:
            st.info("No second text column found for a share chart.")
    with right2:
        st.markdown(f"<div class='chart-title'>📊 Spread of {metric or 'values'}</div>", unsafe_allow_html=True)
        if metric:
            h = df[[metric]].dropna().rename(columns={metric: "v"})
            ch = alt.Chart(h).mark_bar(color=PALETTE[1], cornerRadiusEnd=3).encode(
                x=alt.X("v:Q", bin=alt.Bin(maxbins=25), title=str(metric)),
                y=alt.Y("count()", title="rows"),
                tooltip=[alt.Tooltip("count()", title="rows")],
            )
            _alt_show(_style(ch, 320), use_container_width=True)
        else:
            st.info("No numeric column found for a distribution chart.")

    # ---- Additional analytics gallery ----
    section("✨ Advanced visual analytics", "advanced-analytics")
    extra_left, extra_right = st.columns(2)
    with extra_left:
        st.markdown("<div class='chart-title'>📦 Value spread by category</div>", unsafe_allow_html=True)
        if cat and metric and pd.api.types.is_numeric_dtype(df[metric]):
            box_df = df[[cat, metric]].dropna().copy()
            box_df[cat] = box_df[cat].astype(str)
            keep_groups = box_df[cat].value_counts().head(12).index
            box_df = box_df[box_df[cat].isin(keep_groups)]
            box = alt.Chart(box_df).mark_boxplot(extent="min-max", size=28).encode(
                x=alt.X(f"{cat}:N", sort="-y", title=str(cat), axis=alt.Axis(labelAngle=-35)),
                y=alt.Y(f"{metric}:Q", title=str(metric)),
                color=alt.Color(f"{cat}:N", scale=alt.Scale(range=PALETTE), legend=None),
                tooltip=[alt.Tooltip(f"{cat}:N"), alt.Tooltip(f"{metric}:Q", format=",.2f")]
            )
            _alt_show(_style(box, 330), use_container_width=True)
        else:
            st.info("Choose a category and numeric metric to view category-wise spread.")
    with extra_right:
        st.markdown("<div class='chart-title'>🔗 Numeric correlation heatmap</div>", unsafe_allow_html=True)
        corr_cols = [c for c in metrics if pd.api.types.is_numeric_dtype(df[c])][:12]
        if len(corr_cols) >= 2:
            corr = df[corr_cols].corr().reset_index().melt(id_vars="index", var_name="feature", value_name="correlation")
            corr.columns = ["feature_x", "feature_y", "correlation"]
            heat = alt.Chart(corr).mark_rect(cornerRadius=3).encode(
                x=alt.X("feature_x:N", title=None, axis=alt.Axis(labelAngle=-40)),
                y=alt.Y("feature_y:N", title=None),
                color=alt.Color("correlation:Q", scale=alt.Scale(scheme="redblue", domain=[-1, 1])),
                tooltip=["feature_x", "feature_y", alt.Tooltip("correlation:Q", format=".2f")]
            )
            _alt_show(_style(heat, 330), use_container_width=True)
        else:
            st.info("At least two numeric columns are required for correlation analysis.")

    extra_left2, extra_right2 = st.columns(2)
    with extra_left2:
        st.markdown("<div class='chart-title'>📍 Category composition</div>", unsafe_allow_html=True)
        if cat:
            comp = df[cat].astype(str).value_counts().head(12).rename_axis("category").reset_index(name="records")
            comp_chart = alt.Chart(comp).mark_bar(cornerRadiusEnd=5).encode(
                x=alt.X("records:Q", title="Records"),
                y=alt.Y("category:N", sort="-x", title=None),
                color=alt.Color("category:N", scale=alt.Scale(range=PALETTE), legend=None),
                tooltip=["category", "records"]
            )
            _alt_show(_style(comp_chart, 320), use_container_width=True)
        else:
            st.info("No category column is available for composition analysis.")
    with extra_right2:
        st.markdown("<div class='chart-title'>🧾 Missing-value profile</div>", unsafe_allow_html=True)
        missing = df.isna().sum().rename_axis("column").reset_index(name="missing")
        missing = missing[missing["missing"] > 0].sort_values("missing", ascending=False).head(15)
        if not missing.empty:
            miss_chart = alt.Chart(missing).mark_bar(color=PALETTE[2], cornerRadiusEnd=5).encode(
                x=alt.X("missing:Q", title="Missing cells"),
                y=alt.Y("column:N", sort="-x", title=None),
                tooltip=["column", "missing"]
            )
            _alt_show(_style(miss_chart, 320), use_container_width=True)
        else:
            st.success("Excellent — no missing values in the filtered data.")

    # ---- Table + download ----
    st.markdown("<div class='chart-title' style='margin-top:1rem'>🗂️ Rows behind this dashboard</div>", unsafe_allow_html=True)
    st.dataframe(df.head(preview_rows), use_container_width=True, height=260)
    st.download_button("📥 Download these rows (CSV)", df.to_csv(index=False).encode("utf-8-sig"), "dashboard_rows.csv", "text/csv")


def to_snake(name: str) -> str:
    name = str(name).strip().lower().replace(" ", "_")
    return re.sub(r"[^a-z0-9_]", "", name)


def smart_clean(df: pd.DataFrame):
    """One-click cleaning with safe defaults. Returns (cleaned_df, summary_lines, pandas_code_lines)."""
    out = df.copy()
    summary, code = [], []
    rows0, cols0 = out.shape

    text_cols = out.select_dtypes(include=["object", "string"]).columns
    changed = 0
    for c in text_cols:
        before = out[c].copy()
        out[c] = out[c].map(lambda v: re.sub(r"\s+", " ", v).strip() if isinstance(v, str) else v)
        out[c] = out[c].replace({"": np.nan, "nan": np.nan, "NaN": np.nan, "null": np.nan, "NULL": np.nan, "None": np.nan})
        changed += int((before.fillna("§").astype(str) != out[c].fillna("§").astype(str)).sum())
    summary.append(f"Trimmed spaces / blank placeholders in {changed:,} cells")
    code.append(
        "for c in df.select_dtypes(include=['object', 'string']).columns:\n"
        "    df[c] = df[c].map(lambda v: re.sub(r'\\s+', ' ', v).strip() if isinstance(v, str) else v)\n"
        "    df[c] = df[c].replace({'': np.nan, 'nan': np.nan, 'NaN': np.nan, 'null': np.nan, 'NULL': np.nan, 'None': np.nan})"
    )

    names, seen = [], {}
    for c in out.columns:
        n = re.sub(r"[^a-z0-9]+", "_", str(c).strip().lower()).strip("_") or "column"
        seen[n] = seen.get(n, 0) + 1
        names.append(n if seen[n] == 1 else f"{n}_{seen[n]}")
    out.columns = names
    summary.append("Standardized column names to snake_case")
    code.append("df.columns = [re.sub(r'[^a-z0-9]+', '_', str(c).strip().lower()).strip('_') or 'column' for c in df.columns]")

    out = out.dropna(how="all").dropna(axis=1, how="all")
    summary.append(f"Removed {rows0 - out.shape[0]} empty rows and {cols0 - out.shape[1]} empty columns")
    code.append("df = df.dropna(how='all').dropna(axis=1, how='all')")

    fixed = []
    for c in out.select_dtypes(include=["object", "string"]).columns:
        cleaned = out[c].astype(str).str.replace(r"[,\s₹$€%]", "", regex=True)
        nums = pd.to_numeric(cleaned[out[c].notna()], errors="coerce")
        if len(nums) and nums.notna().mean() >= 0.9:
            out[c] = pd.to_numeric(cleaned.where(out[c].notna()), errors="coerce")
            fixed.append(c)
    if fixed:
        summary.append("Converted text to numbers in: " + ", ".join(fixed))
        code.append(
            f"for c in {fixed!r}:\n"
            "    df[c] = pd.to_numeric(df[c].astype(str).str.replace(r'[,\\s₹$€%]', '', regex=True), errors='coerce')"
        )

    dups = int(out.duplicated().sum())
    out = out.drop_duplicates().reset_index(drop=True)
    summary.append(f"Removed {dups:,} duplicate rows")
    code.append("df = df.drop_duplicates().reset_index(drop=True)")
    return out, summary, code


def quality_score(df: pd.DataFrame) -> float:
    cells = max(df.shape[0] * df.shape[1], 1)
    missing_pct = df.isnull().sum().sum() / cells
    dup_pct = df.duplicated().sum() / max(df.shape[0], 1)
    return max(0.0, 100 * (1 - 0.7 * missing_pct - 0.3 * dup_pct))


@st.cache_data(show_spinner=False)
def build_excel(df: pd.DataFrame, sheet: str) -> bytes:
    buf = io.BytesIO()
    with pd.ExcelWriter(buf, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name=sheet)
    return buf.getvalue()


def export_card(icon, title, desc):
    st.markdown(f'<div class="export-card"><h4>{icon} {title}</h4><p>{desc}</p></div>', unsafe_allow_html=True)


# ------------------------------------------------------------------
# 4. Sidebar
# ------------------------------------------------------------------
with st.sidebar:
    st.header("🎨 Appearance & Workspace")
    THEME_OPTIONS = {
        "Midnight Indigo": {"bg":"#080d1b","panel":"#111a31","panel2":"#1a2745","line":"#2b3b60","text":"#eef2ff","muted":"#a5b4d4","primary":"#818cf8","primary_d":"#4f46e5","accent":"#22d3ee","hero1":"#111a3a","hero2":"#3730a3","hero3":"#0e7490"},
        "Ocean Blue": {"bg":"#081525","panel":"#10243b","panel2":"#17324f","line":"#29445f","text":"#e8f2ff","muted":"#9bb2ca","primary":"#38bdf8","primary_d":"#0284c7","accent":"#14b8a6","hero1":"#0b2947","hero2":"#075985","hero3":"#0369a1"},
        "Emerald": {"bg":"#071a18","panel":"#102b27","panel2":"#173b34","line":"#28564b","text":"#e8fff7","muted":"#9bc8b8","primary":"#34d399","primary_d":"#059669","accent":"#2dd4bf","hero1":"#064e3b","hero2":"#047857","hero3":"#0f766e"},
        "Royal Purple": {"bg":"#130d24","panel":"#211735","panel2":"#30204b","line":"#493465","text":"#f3edff","muted":"#b8a8d5","primary":"#a78bfa","primary_d":"#7c3aed","accent":"#e879f9","hero1":"#31205b","hero2":"#5b21b6","hero3":"#7e22ce"},
        "Sunset": {"bg":"#211018","panel":"#351b27","panel2":"#482535","line":"#67364b","text":"#fff0f3","muted":"#d4a9b6","primary":"#fb7185","primary_d":"#e11d48","accent":"#f59e0b","hero1":"#701a35","hero2":"#be123c","hero3":"#c2410c"},
        "Light": {"bg":"#f2f6fc","panel":"#ffffff","panel2":"#eaf0f8","line":"#d5dfec","text":"#17263c","muted":"#60738d","primary":"#2563eb","primary_d":"#1d4ed8","accent":"#0d9488","hero1":"#1e3a8a","hero2":"#2563eb","hero3":"#0e7490"},
    }
    theme_name = st.selectbox("Dashboard theme", list(THEME_OPTIONS), index=0, key="app_theme")
    theme = THEME_OPTIONS[theme_name]
    chart_palette = [theme["primary"], theme["accent"], "#fbbf24", "#c084fc", "#fb7185", "#34d399", "#60a5fa", "#f97316"]
    st.caption("Change the full app look and chart colours instantly.")
    st.markdown("---")
    file_prefix = st.text_input("Export file name", value="converted_data", help="Used for all downloaded files")
    csv_sep_label = st.selectbox("CSV separator", ["Comma ( , )", "Semicolon ( ; )", "Tab", "Pipe ( | )"])
    csv_enc_label = st.selectbox("CSV encoding", ["UTF-8", "UTF-8 with BOM (Excel friendly)", "Latin-1"])
    json_label = st.radio("JSON layout", ["Records (list of rows)", "Columns", "Index"])
    excel_sheet = st.text_input("Excel sheet name", value="CleanedData")
    preview_rows = st.slider("Preview rows", 5, 500, 50, step=5)
    st.markdown("---")
    st.info("💡 Upload a CSV or Excel file to unlock all data operations.")

st.markdown(f"""
<style>
:root {{
 --bg:{theme['bg']}; --panel:{theme['panel']}; --panel2:{theme['panel2']};
 --line:{theme['line']}; --text:{theme['text']}; --muted:{theme['muted']};
 --primary:{theme['primary']}; --primary-d:{theme['primary_d']}; --teal:{theme['accent']};
}}
.stApp {{ background: radial-gradient(circle at 12% 0%, {theme['primary']}22 0, transparent 34rem),
 linear-gradient(180deg,{theme['bg']} 0%,{theme['bg']} 100%); color:{theme['text']}; }}
[data-testid="stSidebar"] {{ background:{theme['bg']}; border-right:1px solid {theme['line']}; }}
[data-testid="stSidebar"] * {{ color:{theme['text']}; }}
.hero {{ background:linear-gradient(125deg,{theme['hero1']},{theme['hero2']},{theme['hero3']}); }}
.hero h1 span, .eyebrow {{ color:{theme['primary']}; }}
.section-title {{ border-left-color:{theme['primary']}; }}
[data-testid="stMetric"] {{ background:{theme['panel']}; border-color:{theme['line']}; }}
.kpi {{ background:{theme['panel']}; border-color:{theme['line']}; }}
.insight, .export-card, .score-wrap {{ background:{theme['panel']}; border-color:{theme['line']}; }}
.stButton button, .stDownloadButton button {{ background:{theme['primary_d']}; border-color:{theme['primary']}; }}
.stTabs [data-baseweb="tab-list"] {{ background:{theme['panel']}; border-color:{theme['line']}; }}
.stTabs [aria-selected="true"] {{ background:{theme['primary_d']}; }}
/* Premium theme polish: make all interactive elements follow the selected palette */
[data-testid="stMetric"] {{ background:linear-gradient(145deg,{theme['panel']},{theme['panel2']}); border:1px solid {theme['line']}; border-top:3px solid {theme['primary']}; border-radius:16px; }}
[data-testid="stMetricLabel"], [data-testid="stMetricLabel"] p {{ color:{theme['muted']} !important; }}
[data-testid="stMetricValue"] {{ color:{theme['text']} !important; }}
.kpi {{ background:linear-gradient(145deg,{theme['panel']},{theme['panel2']}); box-shadow:0 12px 28px {theme['primary']}18; }}
.kpi-v, .chart-title, .score-top b {{ color:{theme['text']} !important; }}
.insight {{ border-left-color:{theme['accent']}; }}
.insight li {{ color:{theme['text']}; }}
[data-testid="stFileUploader"] {{ background:{theme['panel']}; border-color:{theme['primary']} !important; }}
[data-testid="stFileUploader"] section {{ background:{theme['panel2']}; border-radius:12px; }}
.stButton button, .stDownloadButton button {{ background:linear-gradient(120deg,{theme['primary_d']},{theme['primary']}); color:#fff !important; border:1px solid {theme['primary']}; border-radius:11px; box-shadow:0 7px 18px {theme['primary']}35; }}
.stButton button:hover, .stDownloadButton button:hover {{ filter:brightness(1.12); transform:translateY(-2px); }}
.stSelectbox [data-baseweb="select"] > div, .stMultiSelect [data-baseweb="select"] > div, .stTextInput input, .stNumberInput input, .stTextArea textarea {{ background:{theme['panel2']}; border-color:{theme['line']}; color:{theme['text']}; }}
[data-testid="stExpander"] {{ background:{theme['panel']}; border:1px solid {theme['line']}; border-radius:14px; }}
[data-testid="stDataFrame"] {{ border:1px solid {theme['line']}; border-radius:14px; }}
[data-testid="stSidebar"] {{ background:linear-gradient(180deg,{theme['bg']},{theme['panel']}); }}
.hero {{ box-shadow:0 18px 44px {theme['primary']}22; border:1px solid {theme['primary']}55; }}
.section-title {{ color:{theme['text']}; }}
</style>
""", unsafe_allow_html=True)

# ---- Make everything readable in both Streamlit Dark and Light mode ----
APP_DARK = _lum(theme["bg"]) < 0.5            # is the theme chosen in the sidebar dark?
try:                                          # which mode is Streamlit itself in? (newer Streamlit only)
    ST_DARK = {"dark": True, "light": False}.get(st.context.theme.type)
except Exception:
    ST_DARK = None

_NATIVE = '[data-testid="stDataFrame"]'
_FLIP = "filter:invert(1) hue-rotate(180deg);"
if ST_DARK is None:   # unknown -> follow the browser/system setting
    _flip_css = f"@media (prefers-color-scheme: {'light' if APP_DARK else 'dark'}) {{ {_NATIVE} {{ {_FLIP} }} }}"
elif ST_DARK != APP_DARK:
    _flip_css = f"{_NATIVE} {{ {_FLIP} }}"
else:
    _flip_css = ""

st.markdown(f"""
<style>
:root {{ color-scheme:{'dark' if APP_DARK else 'light'}; }}
/* Streamlit paints its own background over the page: make it transparent so OUR theme colour is always visible */
html, body, [data-testid="stApp"], [data-testid="stAppViewContainer"], [data-testid="stMain"], [data-testid="stMainBlockContainer"],
.main, [data-testid="stBottom"], [data-testid="stBottomBlockContainer"], [data-testid="stHeader"], [data-testid="stToolbar"] {{ background:transparent !important; }}
html, body {{ background:{theme['bg']} !important; }}
[data-testid="stSidebar"], [data-testid="stSidebarContent"] {{ background:{theme['bg']} !important; }}
[data-testid="stMarkdownContainer"] {{ color:{theme['text']}; }}
[data-testid="stMarkdownContainer"] code, [data-testid="stCode"], [data-testid="stCode"] pre, [data-testid="stCode"] code, pre {{ background:{theme['panel2']} !important; color:{theme['text']} !important; }}
[data-testid="stTooltipContent"], [data-testid="stTooltipContent"] * {{ background:{theme['panel2']} !important; color:{theme['text']} !important; }}
/* labels, captions, alerts, checkboxes, radios, sliders ... always use the theme's text colour */
[data-testid="stWidgetLabel"], [data-testid="stWidgetLabel"] *,
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] *,
[data-testid="stCheckbox"] label *, [data-testid="stRadio"] label *, [data-testid="stToggle"] label *,
[data-testid="stExpander"] summary *, [data-testid="stAlert"] *,
[data-testid="stFileUploader"] label *, [data-testid="stFileUploaderDropzone"] *:not(button):not(button *),
[data-testid="stSlider"] *, [data-testid="stTickBarMin"], [data-testid="stTickBarMax"],
[data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3,
.stApp h1, .stApp h2, .stApp h3, .stApp h4 {{ color:{theme['text']} !important; }}
.hero h1 {{ color:#fff !important; }}
.hero h1 span, .eyebrow {{ color:{theme['primary'] if APP_DARK else '#9cc3ff'} !important; }}
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] * {{ color:{theme['muted']} !important; }}
/* top toolbar (menu / deploy) */
[data-testid="stToolbar"] *, [data-testid="stHeader"] button {{ color:{theme['text']} !important; }}
/* inputs */
.stTextInput input, .stNumberInput input, .stTextArea textarea, .stDateInput input,
.stSelectbox [data-baseweb="select"] *, .stMultiSelect [data-baseweb="select"] * {{ color:{theme['text']} !important; -webkit-text-fill-color:{theme['text']}; }}
.stTextInput input, .stNumberInput input, .stTextArea textarea, .stDateInput input,
.stSelectbox [data-baseweb="select"] > div, .stMultiSelect [data-baseweb="select"] > div,
[data-testid="stFileUploaderDropzone"] {{ background:{theme['panel2']} !important; border-color:{theme['line']} !important; }}
::placeholder {{ color:{theme['muted']} !important; opacity:.8; }}
/* dropdown lists that open on top of the page */
[data-baseweb="popover"] > div, [data-baseweb="popover"] ul, [data-baseweb="menu"], ul[role="listbox"] {{ background:{theme['panel2']} !important; }}
[data-baseweb="popover"] li, [data-baseweb="popover"] li *, [role="option"], [role="option"] * {{ color:{theme['text']} !important; background:transparent; }}
[data-baseweb="popover"] li:hover, [role="option"]:hover, [role="option"][aria-selected="true"] {{ background:{theme['panel']} !important; }}
/* tags inside multiselect keep white text on the primary colour */
[data-baseweb="tag"] {{ background:{theme['primary_d']} !important; }}
[data-baseweb="tag"], [data-baseweb="tag"] * {{ color:#fff !important; -webkit-text-fill-color:#fff; }}
/* buttons must always have white text */
.stButton button *, .stDownloadButton button * {{ color:#fff !important; }}
/* step pills (top navigation) keep their own colours */
[class*="st-key-stepoff_"] button * {{ color:{theme['muted']} !important; }}
[class*="st-key-stepdone_"] button * {{ color:{theme['accent']} !important; }}
[class*="st-key-stepon_"] button * {{ color:#fff !important; }}
[class*="st-key-stepoff_"] button:hover *, [class*="st-key-stepdone_"] button:hover * {{ color:{theme['text']} !important; }}
/* tables / charts drawn by Streamlit itself follow the chosen theme */
{_flip_css}
</style>
""", unsafe_allow_html=True)
PALETTE = chart_palette

# ------------------------------------------------------------------
# 5. Main flow
# ------------------------------------------------------------------
has_data = "work_df" in st.session_state and "raw_df" in st.session_state
page = st.session_state.get("page", 1)
render_header(page)
if not has_data and page != 1:
    st.info(f"📂 Step {page} needs a file. Open **01 Upload** above, add your CSV or Excel file, then come back here.")
    st.stop()

# ---------------- Page 1: Upload (the uploader lives only here) ----------------
if page == 1:
    section("📂 1. Upload", "top")
    uploaded_file = st.file_uploader(
        "Drop a file here or browse", type=["csv", "xlsx", "xls"], key=f"uploader_{st.session_state.get('uploader_n', 0)}"
    )
    if uploaded_file is not None:
        new_key = f"{uploaded_file.name}-{uploaded_file.size}"
        if st.session_state.get("file_key") != new_key:
            try:
                if uploaded_file.name.lower().endswith(".csv"):
                    raw = pd.read_csv(uploaded_file)
                else:
                    raw = pd.read_excel(uploaded_file)
            except Exception as e:
                st.error(f"Error loading file: {e}")
                st.stop()
            st.session_state["raw_df"] = raw
            st.session_state["work_df"] = raw.copy()
            st.session_state["file_key"] = new_key
            st.session_state["file_name"] = uploaded_file.name
            st.session_state["transformed"] = False
            st.session_state["log"] = []
            st.session_state["exported"] = False
            st.session_state.pop("smart_summary", None)
            st.rerun()
    if "work_df" not in st.session_state:
        st.info("👆 Upload your Excel or CSV file above. After that, use steps 02, 03 and 04 at the top.")
        st.stop()

    df = st.session_state["work_df"]
    st.success(f"✅ File **'{st.session_state['file_name']}'** loaded successfully!")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Total Rows", f"{df.shape[0]:,}")
    m2.metric("Total Columns", df.shape[1])
    m3.metric("Missing Values", f"{int(df.isnull().sum().sum()):,}")
    m4.metric("Duplicate Rows", f"{int(df.duplicated().sum()):,}")

    score = quality_score(df)
    st.markdown(
        f'<div class="score-wrap" style="margin-top:1rem"><div class="score-top"><span>Data quality score</span><b>{score:.0f} / 100</b></div>'
        f'<div class="bar"><div style="width:{score:.0f}%"></div></div></div>',
        unsafe_allow_html=True,
    )
    st.write("")
    n1, n2, _ = st.columns([1.2, 1.2, 3])
    with n1:
        go_next("Next: Inspect & Profile →", 2)
    if n2.button("🗑️ Remove file"):
        for k in ("raw_df", "work_df", "file_key", "file_name", "transformed", "log", "exported", "smart_summary"):
            st.session_state.pop(k, None)
        st.session_state["uploader_n"] = st.session_state.get("uploader_n", 0) + 1
        st.rerun()
    st.stop()

# ---------------- Pages 2-4 work on the data kept in session ----------------
raw_df: pd.DataFrame = st.session_state["raw_df"]
df: pd.DataFrame = st.session_state["work_df"]
file_key = st.session_state["file_key"]
file_name = st.session_state["file_name"]

if page == 2:
    # ---------------- Section 1: Profile ----------------
    section("📊 2. Inspect & Profile", "profile")
    st.dataframe(df.head(preview_rows), use_container_width=True, height=300)

    p1, p2 = st.tabs(["📈 Summary & Types", "🕳️ Missing Values Chart"])
    with p1:
        ca, cb = st.columns(2)
        with ca:
            st.write("**Summary Statistics**")
            st.dataframe(df.describe(include="all").astype(str), use_container_width=True)
        with cb:
            st.write("**Column Types & Nulls**")
            info_df = pd.DataFrame(
                {
                    "Column": df.columns,
                    "Type": df.dtypes.astype(str).values,
                    "Nulls": df.isnull().sum().values,
                    "Unique": [df[c].nunique() for c in df.columns],
                }
            )
            st.dataframe(info_df, use_container_width=True, hide_index=True)
    with p2:
        nulls = df.isnull().sum()
        if nulls.sum() == 0:
            st.success("🎉 No missing values — your data is complete!")
        else:
            _mv = nulls[nulls > 0].rename_axis("column").reset_index(name="missing")
            _alt_show(_style(alt.Chart(_mv).mark_bar(color="#f59e0b", cornerRadiusEnd=4).encode(
                x=alt.X("missing:Q", title="Missing cells"), y=alt.Y("column:N", sort="-x", title=None),
                tooltip=["column", "missing"]), 320))
    st.write("")
    go_next("Next: Clean & Transform →", 3)

if page == 3:
    # ---------------- Section 2: Transform ----------------
    section("🛠️ 3. Clean & Transform", "clean")
    tab1, tab2, tab3 = st.tabs(["🧹 Cleaning Rules", "✏️ Rename Columns", "🔄 Type Casting & Filtering"])

    with tab1:
        c1, c2 = st.columns(2)
        with c1:
            drop_dup = st.checkbox("Remove duplicate rows")
            fill_na = st.checkbox("Fill missing values")
            na_fill_val = "N/A"
            if fill_na:
                na_fill_val = st.text_input("Value for missing data", value="N/A")
        with c2:
            clean_cols = st.checkbox("Standardize column names (lowercase & snake_case)")
            strip_text = st.checkbox("Trim whitespace in text cells")

    with tab2:
        st.caption("Rename specific columns (ignored if 'Standardize column names' is ticked).")
        new_column_names = {}
        rcols = st.columns(3)
        for i, col in enumerate(df.columns):
            with rcols[i % 3]:
                new_column_names[col] = st.text_input(f"`{col}`", value=col, key=f"rename_{file_key}_{col}")

    with tab3:
        t1, t2 = st.columns(2)
        with t1:
            st.write("**Cast column type**")
            cast_col = st.selectbox("Column", ["None"] + list(df.columns), key="cast_col")
            cast_type = st.selectbox("Convert to", ["Text", "Integer", "Decimal", "Date/Time"], key="cast_type")
        with t2:
            st.write("**Filter rows**")
            filter_col = st.selectbox("Filter by column", ["None"] + list(df.columns), key="filter_col")
            filter_val = None
            if filter_col != "None":
                unique_vals = df[filter_col].dropna().unique()
                if len(unique_vals) < 50:
                    filter_val = st.selectbox("Value to keep", options=unique_vals)
                else:
                    filter_val = st.text_input("Keep rows containing:")

    b0, b1, b2, _ = st.columns([1.3, 1.3, 1, 1])
    smart_clicked = b0.button("⚡ One-click Smart Clean", type="primary", help="Trim spaces, fix column names, remove empty & duplicate rows, detect numbers")
    apply_clicked = b1.button("✨ Apply Transformations")
    reset_clicked = b2.button("↩️ Reset to original")

    if smart_clicked:
        cleaned, summary_lines, code_lines = smart_clean(df)
        st.session_state["work_df"] = cleaned
        st.session_state["transformed"] = True
        st.session_state.setdefault("log", []).extend(code_lines)
        st.session_state["smart_summary"] = summary_lines
        st.rerun()

    if reset_clicked:
        st.session_state["work_df"] = raw_df.copy()
        st.session_state["transformed"] = False
        st.session_state["log"] = []
        st.session_state.pop("smart_summary", None)
        st.session_state["exported"] = False
        st.rerun()

    if apply_clicked:
        out = df.copy()
        if drop_dup:
            out = out.drop_duplicates()
        if strip_text:
            for c in out.select_dtypes(include="object").columns:
                out[c] = out[c].apply(lambda v: v.strip() if isinstance(v, str) else v)
        if cast_col != "None":
            try:
                if cast_type == "Text":
                    out[cast_col] = out[cast_col].astype(str)
                elif cast_type == "Integer":
                    out[cast_col] = pd.to_numeric(out[cast_col], errors="coerce").astype("Int64")
                elif cast_type == "Decimal":
                    out[cast_col] = pd.to_numeric(out[cast_col], errors="coerce")
                else:
                    out[cast_col] = pd.to_datetime(out[cast_col], errors="coerce")
            except Exception as e:
                st.warning(f"Could not cast `{cast_col}`: {e}")
        if filter_col != "None" and filter_val not in (None, ""):
            out = out[out[filter_col].astype(str).str.contains(str(filter_val), na=False, regex=False)]
        if fill_na:
            out = out.fillna(na_fill_val)
        if clean_cols:
            out.columns = [to_snake(c) for c in out.columns]
        else:
            out = out.rename(columns=new_column_names)
        steps = st.session_state.setdefault("log", [])
        if drop_dup:
            steps.append("df = df.drop_duplicates()")
        if strip_text:
            steps.append(
                "for c in df.select_dtypes(include='object').columns:\n"
                "    df[c] = df[c].apply(lambda v: v.strip() if isinstance(v, str) else v)"
            )
        if cast_col != "None":
            cast_code = {
                "Text": f"df[{cast_col!r}] = df[{cast_col!r}].astype(str)",
                "Integer": f"df[{cast_col!r}] = pd.to_numeric(df[{cast_col!r}], errors='coerce').astype('Int64')",
                "Decimal": f"df[{cast_col!r}] = pd.to_numeric(df[{cast_col!r}], errors='coerce')",
                "Date/Time": f"df[{cast_col!r}] = pd.to_datetime(df[{cast_col!r}], errors='coerce')",
            }[cast_type]
            steps.append(cast_code)
        if filter_col != "None" and filter_val not in (None, ""):
            steps.append(
                f"df = df[df[{filter_col!r}].astype(str).str.contains({str(filter_val)!r}, na=False, regex=False)]"
            )
        if fill_na:
            steps.append(f"df = df.fillna({na_fill_val!r})")
        if clean_cols:
            steps.append(
                "df.columns = [re.sub(r'[^a-z0-9_]', '', str(c).strip().lower().replace(' ', '_')) for c in df.columns]"
            )
        else:
            changed = {k: v for k, v in new_column_names.items() if k != v}
            if changed:
                steps.append(f"df = df.rename(columns={changed!r})")
        st.session_state["work_df"] = out
        st.session_state["transformed"] = True
        st.rerun()

    if st.session_state.get("transformed"):
        st.success(f"✨ Transformations applied — {df.shape[0]:,} rows × {df.shape[1]} columns ready for export.")
        if st.session_state.get("smart_summary"):
            with st.expander("📋 What the Smart Clean changed", expanded=True):
                for line in st.session_state["smart_summary"]:
                    st.markdown(f"- {line}")

    # ---------------- Section 3: Analyze & Advanced Tools ----------------
    section("🧪 Analyze, Visualize & Advanced Tools", "analyze")


    def commit(new_df: pd.DataFrame, code: str):
        """Save a new working dataframe, log the pandas code, and refresh."""
        st.session_state["work_df"] = new_df
        st.session_state["transformed"] = True
        st.session_state.setdefault("log", []).append(code)
        st.rerun()


    num_cols = df.select_dtypes(include="number").columns.tolist()
    all_cols = df.columns.tolist()

    a1, a2, a3, a4, a5 = st.tabs(
        ["📈 Charts", "🧮 Group & Pivot", "🚨 Outliers & Columns", "🔍 Find & Replace", "🔗 Merge Files"]
    )

    # ---- Charts ----
    with a1:
        if not all_cols:
            st.info("No columns available.")
        else:
            text_cols = [c for c in all_cols if c not in num_cols]
            x_default = all_cols.index(text_cols[0]) if text_cols else 0
            k1, k2, k3, k4, k5 = st.columns([1, 1.3, 1.3, 0.9, 1])
            chart_type = k1.selectbox("Chart type", ["Bar", "Line", "Area", "Scatter", "Histogram"], key="chart_type")
            x_col = k2.selectbox("X axis / column", all_cols, index=x_default, key="chart_x")
            y_col = k3.selectbox("Y axis (numeric)", ["(count)"] + num_cols, key="chart_y")
            agg_fn = k4.selectbox("Combine by", ["sum", "mean", "median", "max", "min"], key="chart_agg", disabled=y_col == "(count)")
            top_n = k5.slider("Show top", 5, 50, 15, key="chart_top")

            def _title(label):
                return f"{agg_fn} of {y_col}" if y_col != "(count)" else "count"

            try:
                if chart_type == "Histogram":
                    if x_col in num_cols:
                        if _is_id_like(df, x_col):
                            useful = [c for c in num_cols if c != x_col and not _is_id_like(df, c)]
                            st.warning(
                                f"'{x_col}' looks like an ID (almost every value is different), so its histogram is always flat. "
                                + (f"Try one of these instead: {', '.join(useful[:6])}." if useful else "Pick a column like Sales, Profit or Age.")
                            )
                        counts, edges = np.histogram(df[x_col].dropna(), bins=20)
                        hist = pd.DataFrame(
                            {"range": [f"{lo_:.1f} to {hi_:.1f}" for lo_, hi_ in zip(edges[:-1], edges[1:])], "count": counts}
                        )
                        _alt_show(_style(
                            alt.Chart(hist).mark_bar(color=PALETTE[1]).encode(
                                x=alt.X("range:N", sort=None, title=x_col), y=alt.Y("count:Q", title="rows"), tooltip=["range", "count"]
                            ), 340))
                    else:
                        st.info(f"A histogram needs a numeric column, but '{x_col}' is text. Pick a number column in X axis, or choose Bar with Y = (count) to see how often each value appears.")
                elif chart_type == "Scatter":
                    if y_col == "(count)" or x_col not in num_cols:
                        st.info("Scatter needs a numeric X column and a numeric Y column.")
                    else:
                        _alt_show(_style(alt.Chart(df[[x_col, y_col]].dropna()).mark_circle(color=PALETTE[0], size=55, opacity=.7).encode(
                            x=alt.X(f"{x_col}:Q", title=x_col), y=alt.Y(f"{y_col}:Q", title=y_col),
                            tooltip=[alt.Tooltip(f"{x_col}:Q"), alt.Tooltip(f"{y_col}:Q")]), 340))
                else:
                    if y_col == "(count)":
                        plot = df[x_col].value_counts().rename_axis("label").reset_index(name="value")
                    else:
                        plot = df.groupby(x_col, dropna=False)[y_col].agg(agg_fn).reset_index()
                        plot.columns = ["label", "value"]
                    total_groups = len(plot)
                    numeric_x = pd.api.types.is_numeric_dtype(plot["label"])
                    date_x = pd.api.types.is_datetime64_any_dtype(plot["label"])
                    if chart_type == "Bar":
                        plot = plot.nlargest(top_n, "value")
                    else:
                        plot = plot.sort_values("label").head(500)
                    if not (numeric_x or date_x):
                        plot["label"] = plot["label"].astype(str)
                    base = alt.Chart(plot)
                    if chart_type == "Bar":
                        chart = base.mark_bar(color=PALETTE[0]).encode(
                            x=alt.X("label:N", sort="-y", title=x_col, axis=alt.Axis(labelAngle=-45)),
                            y=alt.Y("value:Q", title=_title(y_col)), tooltip=["label", "value"],
                        )
                    else:
                        xtype = "T" if date_x else ("Q" if numeric_x else "N")
                        mark = base.mark_line(color=PALETTE[0], point=True) if chart_type == "Line" else base.mark_area(color=PALETTE[0], opacity=0.45)
                        chart = mark.encode(
                            x=alt.X(f"label:{xtype}", title=x_col), y=alt.Y("value:Q", title=_title(y_col)), tooltip=["label", "value"]
                        )
                    _alt_show(_style(chart, 340))
                    if chart_type == "Bar" and total_groups > top_n:
                        st.caption(f"Showing the top {top_n} of {total_groups:,} groups (largest first). Use the 'Show top' slider to see more.")
            except Exception as e:
                st.warning(f"Could not draw chart: {e}")
            if len(num_cols) >= 2:
                with st.expander("🔥 Correlation matrix"):
                    st.dataframe(df[num_cols].corr().round(2), use_container_width=True)

    # ---- Group & Pivot ----
    with a2:
        if not num_cols:
            st.info("Need at least one numeric column for group/pivot summaries.")
        else:
            g1, g2, g3 = st.columns(3)
            grp_cols = g1.multiselect("Group by", all_cols, key="grp_cols")
            val_col = g2.selectbox("Value column", num_cols, key="grp_val")
            agg = g3.selectbox("Aggregate", ["sum", "mean", "median", "min", "max", "count", "nunique"], key="grp_agg")
            if grp_cols:
                grouped = df.groupby(grp_cols, dropna=False)[val_col].agg(agg).reset_index()
                st.dataframe(grouped, use_container_width=True, height=260)
                gb1, gb2 = st.columns(2)
                gb1.download_button(
                    "📥 Download summary CSV", grouped.to_csv(index=False).encode("utf-8"), "summary.csv", "text/csv",
                    use_container_width=True,
                )
                if gb2.button("➡️ Use summary as working data", use_container_width=True):
                    commit(grouped, f"df = df.groupby({grp_cols!r}, dropna=False)[{val_col!r}].agg({agg!r}).reset_index()")
            else:
                st.caption("Pick one or more columns to group by.")

    # ---- Outliers & Columns ----
    with a3:
        o1, o2 = st.columns(2)
        with o1:
            st.write("**Outlier detection (IQR rule)**")
            if num_cols:
                out_col = st.selectbox("Numeric column", num_cols, key="out_col")
                s = df[out_col].dropna()
                q1, q3 = s.quantile(0.25), s.quantile(0.75)
                iqr = q3 - q1
                lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
                mask = (df[out_col] < lo) | (df[out_col] > hi)
                st.metric("Outliers found", int(mask.sum()))
                st.caption(f"Valid range: {lo:.2f} → {hi:.2f}")
                if mask.sum() > 0:
                    with st.expander("Show outlier rows"):
                        st.dataframe(df[mask], use_container_width=True)
                    if st.button("🗑️ Remove outlier rows"):
                        commit(
                            df[~mask],
                            f"_s = df[{out_col!r}]; _q1, _q3 = _s.quantile(.25), _s.quantile(.75); _i = _q3 - _q1\n"
                            f"df = df[~((_s < _q1 - 1.5*_i) | (_s > _q3 + 1.5*_i))]",
                        )
            else:
                st.info("No numeric columns.")
        with o2:
            st.write("**Column tools**")
            drop_cols = st.multiselect("Drop columns", all_cols, key="drop_cols")
            if drop_cols and st.button("🗑️ Drop selected columns"):
                commit(df.drop(columns=drop_cols), f"df = df.drop(columns={drop_cols!r})")

            sort_col = st.selectbox("Sort by", ["None"] + all_cols, key="sort_col")
            sort_asc = st.radio("Order", ["Ascending", "Descending"], horizontal=True, key="sort_order") == "Ascending"
            if sort_col != "None" and st.button("↕️ Apply sort"):
                commit(df.sort_values(sort_col, ascending=sort_asc), f"df = df.sort_values({sort_col!r}, ascending={sort_asc})")

            split_col = st.selectbox("Split text column", ["None"] + all_cols, key="split_col")
            split_delim = st.text_input("Delimiter", value=" ", key="split_delim")
            if split_col != "None" and split_delim and st.button("✂️ Split into new columns"):
                parts = df[split_col].astype(str).str.split(split_delim, expand=True)
                parts.columns = [f"{split_col}_{i + 1}" for i in range(parts.shape[1])]
                commit(
                    pd.concat([df, parts], axis=1),
                    f"_p = df[{split_col!r}].astype(str).str.split({split_delim!r}, expand=True)\n"
                    f"_p.columns = [f'{split_col}_{{i+1}}' for i in range(_p.shape[1])]\n"
                    f"df = pd.concat([df, _p], axis=1)",
                )

    # ---- Find & Replace ----
    with a4:
        f1, f2, f3 = st.columns(3)
        fr_col = f1.selectbox("Column", all_cols, key="fr_col")
        fr_find = f2.text_input("Find", key="fr_find")
        fr_repl = f3.text_input("Replace with", key="fr_repl")
        fr_regex = st.checkbox("Use regular expression", key="fr_regex")
        if fr_find:
            try:
                hits = int(df[fr_col].astype(str).str.contains(fr_find, regex=fr_regex, na=False).sum())
                st.caption(f"{hits:,} matching cells.")
            except re.error as e:
                st.warning(f"Invalid regex: {e}")
                hits = 0
            if hits and st.button("🔁 Replace all"):
                new = df.copy()
                new[fr_col] = new[fr_col].astype(str).str.replace(fr_find, fr_repl, regex=fr_regex)
                commit(new, f"df[{fr_col!r}] = df[{fr_col!r}].astype(str).str.replace({fr_find!r}, {fr_repl!r}, regex={fr_regex})")

    # ---- Merge ----
    with a5:
        other_file = st.file_uploader("Second file to merge with", type=["csv", "xlsx", "xls"], key="merge_file")
        if other_file is not None:
            try:
                other = pd.read_csv(other_file) if other_file.name.lower().endswith(".csv") else pd.read_excel(other_file)
                st.dataframe(other.head(10), use_container_width=True)
                m_1, m_2, m_3 = st.columns(3)
                key_left = m_1.selectbox("Key in current data", all_cols, key="mk_left")
                key_right = m_2.selectbox("Key in second file", other.columns.tolist(), key="mk_right")
                how = m_3.selectbox("Join type", ["left", "inner", "outer", "right"], key="mk_how")
                if st.button("🔗 Merge now"):
                    merged = df.merge(other, how=how, left_on=key_left, right_on=key_right, suffixes=("", "_2"))
                    commit(
                        merged,
                        f"other = pd.read_csv('second_file.csv')  # your second file\n"
                        f"df = df.merge(other, how={how!r}, left_on={key_left!r}, right_on={key_right!r}, suffixes=('', '_2'))",
                    )
            except Exception as e:
                st.error(f"Could not read second file: {e}")
        else:
            st.caption("Upload another CSV/Excel file to join it with your current data (like a SQL JOIN, but visual).")
    st.write("")
    go_next("Next: Export →", 4)

if page == 4:
    # ---------------- Section 4: Export ----------------
    section("📥 4. Export", "export")
    exported = False

    csv_sep = {"Comma ( , )": ",", "Semicolon ( ; )": ";", "Tab": "\t", "Pipe ( | )": "|"}[csv_sep_label]
    csv_enc = {"UTF-8": "utf-8", "UTF-8 with BOM (Excel friendly)": "utf-8-sig", "Latin-1": "latin-1"}[csv_enc_label]
    json_orient = {"Records (list of rows)": "records", "Columns": "columns", "Index": "index"}[json_label]
    prefix = file_prefix.strip() or "converted_data"

    csv_data = df.to_csv(index=False, sep=csv_sep).encode(csv_enc, errors="replace")
    json_data = df.to_json(orient=json_orient, indent=4, date_format="iso")
    excel_data = build_excel(df, (excel_sheet.strip() or "CleanedData")[:31])
    html_data = df.to_html(index=False, border=0)

    e1, e2 = st.columns(2)
    with e1:
        export_card("📄", "CSV", f"Delimited text ({csv_sep_label}, {csv_enc_label}).")
        exported |= bool(st.download_button("📥 Download CSV", csv_data, f"{prefix}.csv", "text/csv", use_container_width=True))
    with e2:
        export_card("📊", "Excel (.xlsx)", "Spreadsheet ready for offline use.")
        exported |= bool(st.download_button(
            "📥 Download Excel",
            excel_data,
            f"{prefix}.xlsx",
            "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
        ))

    st.write("")
    e3, e4 = st.columns(2)
    with e3:
        export_card("🌐", "JSON", f"Structured data for APIs ({json_label.split(' (')[0].lower()} layout).")
        exported |= bool(st.download_button("📥 Download JSON", json_data, f"{prefix}.json", "application/json", use_container_width=True))
    with e4:
        export_card("🌍", "HTML table", "Ready-to-embed table for web pages or emails.")
        exported |= bool(st.download_button("📥 Download HTML", html_data, f"{prefix}.html", "text/html", use_container_width=True))

    st.write("")
    e5, e6 = st.columns(2)
    with e5:
        export_card("🐍", "Python (pandas) script", "Reproduce every cleaning step you applied, as a re-runnable script.")
        log_lines = st.session_state.get("log", [])
        reader = "pd.read_csv" if file_name.lower().endswith(".csv") else "pd.read_excel"
        py_script = (
            "import re\nimport pandas as pd\n\n"
            f"df = {reader}({file_name!r})\n\n"
            + ("\n".join(log_lines) if log_lines else "# (no transformations applied yet)")
            + "\n\ndf.to_csv('cleaned_output.csv', index=False)\nprint(df.head())\n"
        )
        exported |= bool(st.download_button("📥 Download Python script", py_script, "clean_data.py", "text/x-python", use_container_width=True))
    with e6:
        export_card("📝", "Quality report", "Short text summary of rows, columns, nulls, duplicates and score.")
        report = (
            f"Data Quality Report\n===================\nFile: {file_name}\n"
            f"Rows: {df.shape[0]:,}\nColumns: {df.shape[1]}\n"
            f"Missing values: {int(df.isnull().sum().sum()):,}\nDuplicate rows: {int(df.duplicated().sum()):,}\n"
            f"Quality score: {quality_score(df):.0f}/100\n\nColumns:\n"
            + "\n".join(f"- {c} ({t}), nulls={int(df[c].isnull().sum())}" for c, t in zip(df.columns, df.dtypes.astype(str)))
        )
        exported |= bool(st.download_button("📥 Download TXT report", report, "quality_report.txt", "text/plain", use_container_width=True))
        report_html = f"""<!doctype html><html><head><meta charset="utf-8"><title>Data Quality Report</title>
        <style>body{{font-family:Arial,sans-serif;background:#f3f6fb;color:#17263c;margin:0;padding:36px}}
        .wrap{{max-width:900px;margin:auto;background:white;padding:34px;border-radius:18px;box-shadow:0 8px 30px #18304a18}}
        h1{{color:#17408a;margin-bottom:4px}}.sub{{color:#60738d}}.grid{{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:24px 0}}
        .k{{padding:16px;background:#eef4ff;border-radius:12px}}.k b{{display:block;font-size:24px;margin-top:8px}}
        table{{border-collapse:collapse;width:100%;margin-top:14px}}th,td{{padding:10px;border-bottom:1px solid #dce5f0;text-align:left}}
        th{{background:#eaf1fb}}.good{{color:#087f5b;font-weight:bold}}</style></head><body><div class="wrap">
        <h1>📊 Data Quality Report</h1><div class="sub">Generated by Data ETL & Converter Pro · {file_name}</div>
        <div class="grid"><div class="k">Total rows<b>{df.shape[0]:,}</b></div>
        <div class="k">Columns<b>{df.shape[1]}</b></div><div class="k">Missing cells<b>{int(df.isnull().sum().sum()):,}</b></div>
        <div class="k">Quality score<b>{quality_score(df):.0f}/100</b></div></div>
        <p>Duplicate rows: <b>{int(df.duplicated().sum()):,}</b></p>
        <h2>Column health</h2>{pd.DataFrame({"Column":df.columns,"Data type":df.dtypes.astype(str).values,
        "Missing":df.isnull().sum().values,"Unique values":[df[c].nunique() for c in df.columns]}).to_html(index=False)}
        <h2>Summary statistics</h2>{df.describe(include="all").fillna("").to_html()}
        <p class="good">Report generated successfully.</p></div></body></html>"""
        exported |= bool(st.download_button("🌐 Download designed HTML report", report_html, "data_quality_report.html", "text/html", use_container_width=True))

    with st.expander("👁️ Preview Python script"):
        st.code(py_script, language="python")

    st.write("")
    go_next("Next: Dashboard →", 5)

if page == 5:
    render_dashboard(df, preview_rows)