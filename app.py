
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Railway Motor Monitoring",
    page_icon="🚆",
    layout="wide"
)

st.title("🚆 Railway Traction Motor Health Monitoring")
st.caption("Python-based simulated motor condition monitoring system")

# Load dataset
df = pd.read_csv("motor_health_report.csv")

# Sidebar
st.sidebar.header("Monitoring Controls")

selected_condition = st.sidebar.selectbox(
    "Select Operating Condition",
    ["All"] + sorted(df["Condition"].unique().tolist())
)

if selected_condition != "All":
    data = df[df["Condition"] == selected_condition]
else:
    data = df.copy()

# Summary metrics
st.subheader("Motor Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Average Temperature",
    f"{data['Temperature'].mean():.2f} °C"
)

col2.metric(
    "Average Vibration",
    f"{data['Vibration'].mean():.2f} mm/s"
)

col3.metric(
    "Average Current",
    f"{data['Current'].mean():.2f} A"
)

# Health status
st.subheader("Motor Health Status")

normal_count = (data["Alert_Level"] == "GREEN").sum()
warning_count = (data["Alert_Level"] == "YELLOW").sum()
critical_count = (data["Alert_Level"] == "RED").sum()

c1, c2, c3 = st.columns(3)

c1.metric("Normal", normal_count)
c2.metric("Warning", warning_count)
c3.metric("Critical", critical_count)

# Temperature graph
st.subheader("Temperature Monitoring")

fig1 = px.line(
    data,
    x="Sample",
    y="Temperature",
    title="Motor Temperature Variation"
)

st.plotly_chart(fig1, use_container_width=True)

# Vibration graph
st.subheader("Vibration Monitoring")

fig2 = px.line(
    data,
    x="Sample",
    y="Vibration",
    title="Motor Vibration Variation"
)

st.plotly_chart(fig2, use_container_width=True)

# Current graph
st.subheader("Current Monitoring")

fig3 = px.line(
    data,
    x="Sample",
    y="Current",
    title="Motor Current Variation"
)

st.plotly_chart(fig3, use_container_width=True)

# Fault distribution
st.subheader("Fault Distribution")

fault_counts = data["Detected_Status"].value_counts().reset_index()
fault_counts.columns = ["Condition", "Count"]

fig4 = px.bar(
    fault_counts,
    x="Condition",
    y="Count",
    title="Detected Motor Conditions"
)

st.plotly_chart(fig4, use_container_width=True)

# Maintenance recommendations
st.subheader("Maintenance Recommendations")

st.dataframe(
    data[[
        "Temperature",
        "Vibration",
        "Current",
        "Detected_Status",
        "Alert_Level",
        "Maintenance_Recommendation"
    ]],
    use_container_width=True
)

st.caption(
    "Educational prototype using simulated data. "
    "Not intended for real railway safety decisions."
)
