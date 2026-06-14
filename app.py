import streamlit as st
from helpers import analyze_weather_risk, fetch_weather, get_recommendations

st.set_page_config(
    page_title="Live Disaster Risk Dashboard",
    page_icon="🌦️",
    layout="wide",
)

if "api_key" not in st.session_state:
    st.session_state.api_key = "5099d0bb289c5d19e13c4a4ad1bf58c4"

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #0b1225 0%, #17203a 100%);
        color: #e2e8f0;
    }
    .stSidebar {
        background: rgba(15, 23, 42, 0.95);
        border-right: 1px solid rgba(148, 163, 184, 0.18);
        backdrop-filter: blur(12px);
    }
    .stButton > button {
        background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
        color: #ffffff;
        border-radius: 14px;
        padding: 14px 18px !important;
        font-weight: 600;
    }
    .stButton > button:hover {
        background: linear-gradient(135deg, #1d4ed8 0%, #1e40af 100%);
    }
    .stSelectbox > div > div > div {
        background-color: rgba(15, 23, 42, 0.8) !important;
        color: #e2e8f0 !important;
        border-radius: 14px !important;
        border: 1px solid rgba(148, 163, 184, 0.25) !important;
    }
    .metric-card {
        background: rgba(15, 23, 42, 0.85);
        border: 1px solid rgba(96, 165, 250, 0.18);
        border-radius: 24px;
        padding: 24px 22px;
        box-shadow: 0 18px 40px rgba(0, 0, 0, 0.18);
        color: #f8fafc;
    }
    .metric-card .title {
        color: #94a3b8;
        font-size: 13px;
        letter-spacing: 1px;
        text-transform: uppercase;
        margin-bottom: 10px;
    }
    .metric-card .value {
        font-size: 34px;
        font-weight: 700;
        margin-bottom: 6px;
    }
    .metric-card .note {
        color: #a5b4fc;
        font-size: 13px;
    }
    .status-banner {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.12), rgba(59, 130, 246, 0.08));
        border: 1px solid rgba(96, 165, 250, 0.24);
        border-radius: 24px;
        padding: 22px;
        margin-bottom: 22px;
    }
    .status-banner strong {
        color: #f8fafc;
        font-size: 20px;
        display: block;
        margin-bottom: 8px;
    }
    .status-banner p {
        color: #cbd5e1;
        margin: 0;
        line-height: 1.7;
    }
    .summary-card, .recommendation-card {
        background: rgba(15, 23, 42, 0.9);
        border: 1px solid rgba(148, 163, 184, 0.18);
        border-radius: 24px;
        padding: 22px;
        margin-bottom: 20px;
    }
    .summary-card strong {
        color: #f8fafc;
        font-size: 18px;
        display: block;
        margin-bottom: 12px;
    }
    .recommendation-card li {
        margin-bottom: 10px;
        color: #cbd5e1;
        font-size: 14px;
        line-height: 1.75;
    }
    .stButton > button {
        box-shadow: 0 16px 40px rgba(37, 99, 235, 0.22);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.markdown(
        """
        <div style='text-align: center; margin-bottom: 24px;'>
            <h2 style='font-size: 28px; margin: 0; color: #f8fafc;'>Live Disaster Monitor</h2>
            <p style='margin: 10px 0 0; color: #94a3b8; font-size: 13px;'>Weather-based risk assessment only.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("---")
    selected_city = st.selectbox(
        "Select City",
        ["Chennai", "Bangalore", "Mumbai", "Delhi", "Hyderabad", "Kolkata"],
        label_visibility="collapsed",
    )
    st.markdown("<div style='margin-bottom: 16px;'></div>", unsafe_allow_html=True)
    analyze_live = st.button("Analyze Live Situation", use_container_width=True)
    st.markdown("---")
    st.markdown(
        "<p style='font-size: 11px; color: #64748b; text-align: center;'>Powered by OpenWeatherMap</p>",
        unsafe_allow_html=True,
    )
    api_key = st.session_state.api_key

st.markdown(
    """
    <div style='
        background: linear-gradient(135deg, rgba(37, 99, 235, 0.16), rgba(15, 23, 42, 0.95));
        border: 1px solid rgba(100, 116, 139, 0.25);
        border-radius: 22px;
        padding: 36px 34px;
        margin-bottom: 28px;
    '>
        <h1 style='font-size: 44px; margin: 0 0 12px; color: #f8fafc;'>Live Disaster Risk Dashboard</h1>
        <p style='font-size: 16px; margin: 0; color: #cbd5e1; max-width: 760px;'>Get a realistic assessment from current weather conditions. No clutter, no fake metrics, only useful insights.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

weather_metrics = None
analysis_result = None
predicted_risk = None
recommendations = []

if analyze_live:
    with st.spinner("Analyzing live weather..."):
        if not api_key:
            st.error("API key is missing. Please configure OpenWeatherMap credentials.")
        else:
            weather = fetch_weather(api_key, selected_city)
            if not weather:
                st.error("Unable to fetch live weather. Check API key and network connection.")
            else:
                weather_metrics = weather
                predicted_risk, severity, analysis_result = analyze_weather_risk(weather)
                recommendations = get_recommendations(predicted_risk)
                if predicted_risk == "No Major Disaster Risk Detected":
                    st.success("✅ No Major Disaster Risk Detected")
                else:
                    st.warning(f"⚠️ Possible {predicted_risk} Risk")

if weather_metrics:
    st.markdown(
        "<div class='status-banner'>"
        f"<strong>{'✅ No Major Disaster Risk Detected' if predicted_risk == 'No Major Disaster Risk Detected' else '⚠️ Possible ' + predicted_risk + ' Risk'}</strong>"
        f"<p>{analysis_result}</p>"
        "</div>",
        unsafe_allow_html=True,
    )

    metric_cols = st.columns(4)
    values = [
        ("Temperature", f"{weather_metrics.get('temperature', 'N/A')}°C", "Feels like current temperature."),
        ("Humidity", f"{weather_metrics.get('humidity', 'N/A')}%", "Current moisture level in the air."),
        ("Wind Speed", f"{weather_metrics.get('wind_speed', 'N/A')} m/s", "Sustained wind strength.") ,
        ("Condition", f"{weather_metrics.get('condition', 'N/A')}", "Observed weather state."),
    ]
    for col, (label, value, note) in zip(metric_cols, values):
        col.markdown(
            f"<div class='metric-card'>"
            f"<div class='title'>{label}</div>"
            f"<div class='value'>{value}</div>"
            f"<div class='note'>{note}</div>"
            "</div>",
            unsafe_allow_html=True,
        )

    if recommendations:
        st.markdown(
            """
            <div class='recommendation-card'>
                <strong>Preparedness Recommendations</strong>
                <ul>%s</ul>
            </div>
            """ % "".join(f"<li>{item}</li>" for item in recommendations),
            unsafe_allow_html=True,
        )

    if weather_metrics.get("timestamp"):
        st.markdown(f"<p style='color: #94a3b8; font-size: 12px; margin-top: 12px;'>Last updated: {weather_metrics['timestamp']} UTC</p>", unsafe_allow_html=True)
else:
    st.markdown(
        "<div class='summary-card'>"
        "<strong>Ready to analyze live weather</strong>"
        "<p>Select a city and click Analyze Live Situation to begin.</p>"
        "</div>",
        unsafe_allow_html=True,
    )

st.markdown("<div style='margin-top: 32px;'></div>", unsafe_allow_html=True)

st.markdown(
    "<div style='text-align: center; color: #64748b; font-size: 13px;'>Built for realistic live-weather disaster monitoring.</div>",
    unsafe_allow_html=True,
)
