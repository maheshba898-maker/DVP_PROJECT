# ---------------- IMPORT REQUIRED LIBRARIES ----------------
import pandas as pd
import streamlit as st
import plotly.express as px


# ---------------- PAGE CONFIGURATION ----------------
st.set_page_config(
    page_title="Animated Weather Dashboard",
    layout="wide"
)


# ---------------- LOAD WEATHER DATA ----------------
df = pd.read_csv("weather_data.csv")

# Convert Date to datetime
df["Date"] = pd.to_datetime(df["Date"])

# Sort data (VERY IMPORTANT for animation)
df = df.sort_values("Date")

# Create animation frame column
df["Frame"] = df["Date"].dt.strftime("%Y-%m-%d")


# ---------------- SIDEBAR FILTER ----------------
st.sidebar.header("Filter Options")

city = st.sidebar.selectbox(
    "Select City",
    df["City"].unique()
)

filtered_df = df[df["City"] == city]


# ---------------- DASHBOARD TITLE ----------------
st.markdown(
    "<h1 style='text-align:center;'>🌦️ Animated Weather Analysis Dashboard</h1>",
    unsafe_allow_html=True
)


# ---------------- KPI METRICS ----------------
k1, k2, k3, k4 = st.columns(4)

k1.metric("🌡️ Avg Temp (°C)", round(filtered_df["Temperature"].mean(), 1))
k2.metric("💧 Avg Humidity (%)", round(filtered_df["Humidity"].mean(), 1))
k3.metric("🌧️ Total Rainfall (mm)", round(filtered_df["Rainfall"].sum(), 1))
k4.metric("💨 Max Wind Speed", round(filtered_df["Wind Speed"].max(), 1))


# ---------------- TEMPERATURE ANIMATION ----------------
st.subheader("📈 Temperature Trend (Animated)")

fig1 = px.line(
    filtered_df,
    x="Date",
    y="Temperature",
    markers=True,
    animation_frame="Frame",
    title="Temperature Variation Over Time"
)

fig1.update_layout(
    transition_duration=800,
    xaxis_range=[
        filtered_df["Date"].min(),
        filtered_df["Date"].max()
    ],
    yaxis_range=[
        filtered_df["Temperature"].min() - 1,
        filtered_df["Temperature"].max() + 1
    ]
)

st.plotly_chart(fig1, use_container_width=True)


# ---------------- SECOND ROW ----------------
c1, c2 = st.columns(2)

# -------- Rainfall Animation --------
with c1:
    fig2 = px.bar(
        filtered_df,
        x="Date",
        y="Rainfall",
        color="Rainfall",
        animation_frame="Frame",
        title="🌧️ Rainfall Over Time"
    )

    fig2.update_layout(
        transition_duration=700,
        xaxis_range=[
            filtered_df["Date"].min(),
            filtered_df["Date"].max()
        ]
    )

    st.plotly_chart(fig2, use_container_width=True)


# -------- Temp vs Humidity Bubble --------
with c2:
    fig3 = px.scatter(
        filtered_df,
        x="Temperature",
        y="Humidity",
        size="Wind Speed",
        color="Rainfall",
        animation_frame="Frame",
        title="🌡️ Temp vs 💧 Humidity (Bubble Chart)"
    )

    fig3.update_layout(
        transition_duration=700,
        xaxis_range=[
            filtered_df["Temperature"].min() - 1,
            filtered_df["Temperature"].max() + 1
        ],
        yaxis_range=[
            filtered_df["Humidity"].min() - 2,
            filtered_df["Humidity"].max() + 2
        ]
    )

    st.plotly_chart(fig3, use_container_width=True)


# ---------------- WIND SPEED HISTOGRAM ----------------
st.subheader("📊 Wind Speed Distribution")

fig4 = px.histogram(
    filtered_df,
    x="Wind Speed",
    nbins=15,
    title="Wind Speed Distribution"
)

st.plotly_chart(fig4, use_container_width=True)


# ---------------- DATA PREVIEW ----------------
st.subheader("📋 Dataset Preview")
st.dataframe(filtered_df)
