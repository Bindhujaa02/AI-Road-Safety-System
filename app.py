import streamlit as st
import pandas as pd

st.set_page_config(page_title="AI Road Safety Dashboard", page_icon="🚦", layout="wide")

st.title("🚦 AI-Powered Accident-Prone Area Detection")
st.caption("Pothole detection, GPS monitoring and road safety analysis")

st.info(
    "Upload your pothole GPS CSV file to view detected locations. "
    "GPS data is processed for this dashboard session."
)

uploaded_file = st.file_uploader("Upload pothole_locations.csv", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    df.columns = [c.strip().lower() for c in df.columns]

    required = ["latitude", "longitude"]
    if not all(c in df.columns for c in required):
        st.error("CSV must contain Latitude and Longitude columns.")
    else:
        df["latitude"] = pd.to_numeric(df["latitude"], errors="coerce")
        df["longitude"] = pd.to_numeric(df["longitude"], errors="coerce")
        df = df.dropna(subset=required)
        df = df[
            df["latitude"].between(-90, 90)
            & df["longitude"].between(-180, 180)
        ]

        if df.empty:
            st.warning("No valid GPS records found.")
        else:
            a, b, c = st.columns(3)
            a.metric("Total detections", len(df))
            b.metric("Unique GPS locations", df[required].drop_duplicates().shape[0])
            c.metric("Locations recorded", df["latitude"].nunique())

            st.subheader("Detected pothole locations")
            st.map(df.rename(columns={"latitude": "lat", "longitude": "lon"}))

            df["latitude_cluster"] = df["latitude"].round(3)
            df["longitude_cluster"] = df["longitude"].round(3)

            clusters = (
                df.groupby(["latitude_cluster", "longitude_cluster"])
                .size()
                .reset_index(name="detections")
            )

            def risk_level(count):
                if count >= 5:
                    return "HIGH"
                if count >= 3:
                    return "MEDIUM"
                return "LOW"

            clusters["risk_level"] = clusters["detections"].apply(risk_level)

            st.subheader("Potential pothole hazard zones")
            st.caption(
                "Prototype classification based on grouped pothole detections, "
                "not verified accident probability."
            )
            st.dataframe(clusters, use_container_width=True)

            st.subheader("Detection records")
            st.dataframe(df, use_container_width=True)
else:
    st.write("Upload your GPS detection CSV to view the map and risk analysis.")
    st.write("The dashboard is ready for deployment.")