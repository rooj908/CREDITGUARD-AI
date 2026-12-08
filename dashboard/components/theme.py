import streamlit as st
import altair as alt

COLORS = {
    "background": "#07111F",
    "surface": "#101E30",
    "surface_alt": "#17283D",
    "border": "#26384D",
    "text": "#E8F0F8",
    "muted": "#91A4B8",
    "teal": "#28C7B7",
    "green": "#48C78E",
    "blue": "#5B9BF5",
    "purple": "#A78BFA",
    "orange": "#F5A65B",
    "red": "#F07178",
}

CHART_PALETTE = [
    "#28C7B7",
    "#5B9BF5",
    "#A78BFA",
    "#F5A65B",
    "#F07178",
    "#48C78E",
]


def apply_theme():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

    .stApp {
        background: #07111F;
        color: #E8F0F8;
        font-family: 'DM Sans', sans-serif;
    }

    [data-testid="stSidebar"] {
        background: #0B1726;
        border-right: 1px solid #26384D;
    }

    [data-testid="stSidebar"] * {
        color: #DCE7F2;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1500px;
    }

    h1, h2, h3 {
        font-family: 'Manrope', sans-serif !important;
        color: #F2F7FC !important;
        letter-spacing: -0.5px;
    }

    .hero {
        background: linear-gradient(115deg, #10283A 0%, #102338 55%, #123C43 100%);
        border: 1px solid #285064;
        border-radius: 18px;
        padding: 26px 30px;
        margin-bottom: 24px;
    }

    .hero-label {
        color: #55D8C4;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 2px;
    }

    .hero-title {
        font-family: 'Manrope', sans-serif;
        color: #F4F8FC;
        font-size: 29px;
        font-weight: 800;
        margin-top: 8px;
    }

    .hero-subtitle {
        color: #A9BDCE;
        font-size: 13px;
        margin-top: 7px;
    }

    .metric-card {
        background: linear-gradient(145deg, #13243A, #0E1C2D);
        border: 1px solid #263B52;
        border-radius: 14px;
        padding: 18px 20px;
        min-height: 112px;
    }

    .metric-label {
        color: #9CB0C4;
        font-size: 11px;
        font-weight: 600;
        letter-spacing: 1px;
        text-transform: uppercase;
    }

    .metric-value {
        color: #F1F6FB;
        font-family: 'Manrope', sans-serif;
        font-size: 27px;
        font-weight: 800;
        margin-top: 8px;
    }

    .metric-caption {
        color: #7F96AC;
        font-size: 11px;
        margin-top: 4px;
    }

    .section-kicker {
        color: #42CDBB;
        font-size: 10px;
        font-weight: 700;
        letter-spacing: 1.8px;
        text-transform: uppercase;
    }

    .section-heading {
        color: #F0F5FA;
        font-family: 'Manrope', sans-serif;
        font-size: 20px;
        font-weight: 750;
        margin: 4px 0 14px 0;
    }

    .info-panel {
        background: #101E30;
        border: 1px solid #26384D;
        border-radius: 13px;
        padding: 17px 19px;
        color: #B9C9D8;
        font-size: 13px;
    }

    div[data-testid="stDataFrame"] {
        border: 1px solid #26384D;
        border-radius: 10px;
        overflow: hidden;
    }

    .stButton button, .stDownloadButton button {
        border-radius: 9px;
        border: 1px solid #2A6470;
        background: #123B43;
        color: #E9FFFB;
    }

    .stButton button:hover, .stDownloadButton button:hover {
        border-color: #28C7B7;
        color: white;
    }

    [data-testid="stMetric"] {
        background: #101E30;
        border: 1px solid #26384D;
        padding: 14px;
        border-radius: 12px;
    }

    [data-testid="stMetricValue"] {
        color: #F1F6FB;
    }

    hr {
        border-color: #26384D;
    }

    #MainMenu, footer {
        visibility: hidden;
    }
    </style>
    """, unsafe_allow_html=True)


def section_title(kicker, title):
    st.markdown(
        f'<div class="section-kicker">{kicker}</div>'
        f'<div class="section-heading">{title}</div>',
        unsafe_allow_html=True
    )


def metric_card(label, value, caption=""):
    st.markdown(
        f'<div class="metric-card">'
        f'<div class="metric-label">{label}</div>'
        f'<div class="metric-value">{value}</div>'
        f'<div class="metric-caption">{caption}</div>'
        f'</div>',
        unsafe_allow_html=True
    )


def chart_theme(chart):
    return chart.configure_view(
        strokeOpacity=0
    ).configure_axis(
        labelColor="#A9BDCE",
        titleColor="#A9BDCE",
        gridColor="#26384D",
        domainColor="#40546B",
        tickColor="#40546B",
        labelFont="DM Sans",
        titleFont="DM Sans"
    ).configure_legend(
        labelColor="#C7D5E2",
        titleColor="#C7D5E2",
        labelFont="DM Sans",
        titleFont="DM Sans"
    ).configure_title(
        color="#E8F0F8",
        font="Manrope"
    ).configure(background="#101E30")
