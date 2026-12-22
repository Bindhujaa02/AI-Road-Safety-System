
import os
import streamlit as st
import pandas as pd
from dotenv import load_dotenv
from supabase import create_client
from streamlit_autorefresh import st_autorefresh

st.set_page_config(
    page_title="AI Road Safety Dashboard",
    page_icon="🚦",
    layout="wide"
)
st_autorefresh(interval=10000, key="dashboard_refresh")

st.title("🚦 AI-Powered Accident-Prone Area Detection")
st.caption("Live pothole detection, GPS monitoring and road safety analysis")

# Connect to Supabase
load_dotenv()

try:
    supabase_url = st.secrets.get("SUPABASE_URL", os.getenv("SUPABASE_URL"))
    supabase_key = st.secrets.get("SUPABASE_KEY", os.getenv("SUPABASE_KEY"))

    if not supabase_url or not supabase_key:
        st.error("Supabase credentials are missing. Configure Streamlit secrets.")
        st.stop()

    supabase = create_client(supabase_url, supabase_key)

    response = (
        supabase.table("pothole_detections")
        .select("id, detected_at, latitude, longitude, source")
        .order("detected_at", desc=True)
        .execute()
    )

    df = pd.DataFrame(response.data)

except Exception as e:
    st.error(f"Could not load Supabase records: {e}")
    st.stop()

if df.empty:
    st.info("No pothole detections have been recorded yet.")
    st.stop()

# Prepare records
df["latitude"] = pd.to_numeric(df["latitude"], errors="coerce")
df["longitude"] = pd.to_numeric(df["longitude"], errors="coerce")

df = df.dropna(subset=["latitude", "longitude"])
df = df[
    df["latitude"].between(-90, 90)
    & df["longitude"].between(-180, 180)
]

if df.empty:
    st.warning("No valid GPS records are available.")
    st.stop()

# Dashboard metrics
a, b, c = st.columns(3)

a.metric("Total pothole detections", len(df))
b.metric(
    "Unique GPS locations",
    df[["latitude", "longitude"]].drop_duplicates().shape[0]
)
c.metric(
    "Detection sources",
    df["source"].nunique() if "source" in df.columns else 1
)

st.divider()

# Approximate map locations to avoid exposing exact GPS coordinates
st.subheader("🗺️ Pothole Detection Map")

map_df = df.copy()
map_df["latitude"] = map_df["latitude"].round(3)
map_df["longitude"] = map_df["longitude"].round(3)

st.caption("Map points are rounded to approximate locations.")
st.map(
    map_df.rename(columns={
        "latitude": "lat",
        "longitude": "lon"
    })[["lat", "lon"]]
)

# Potential hazard zone grouping
map_df["latitude_cluster"] = map_df["latitude"]
map_df["longitude_cluster"] = map_df["longitude"]

clusters = (
    map_df.groupby(["latitude_cluster", "longitude_cluster"])
    .size()
    .reset_index(name="detections")
)

def risk_level(count):
    if count >= 5:
        return "HIGH"
    elif count >= 3:
        return "MEDIUM"
    return "LOW"

clusters["risk_level"] = clusters["detections"].apply(risk_level)

st.subheader("⚠️ Potential Pothole Hazard Zones")
st.caption(
    "Prototype risk levels are based on grouped detection counts, "
    "not verified accident probability."
)

st.dataframe(clusters, use_container_width=True)

# Recent detection history
st.subheader("📋 Recent Detection History")

display_df = df.copy()

if "detected_at" in display_df.columns:
    display_df["detected_at"] = pd.to_datetime(
        display_df["detected_at"], errors="coerce"
    )

display_df = display_df.drop(columns=["latitude", "longitude"])

st.dataframe(display_df, use_container_width=True)

if st.button("🔄 Refresh Dashboard"):
    st.rerun()

st.caption("Data source: Supabase cloud database")
