
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Smart Agriculture Dashboard",
    page_icon="🌱",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #eef7ee, #f5f8f2);
}
[data-testid="stSidebar"] {
    background: #153d32;
}
[data-testid="stSidebar"] * {
    color: white !important;
}
.main-title {
    font-size: 36px;
    font-weight: 800;
    color: #174b35;
}
.subtitle {
    color: #64796b;
    font-size: 15px;
}
.kpi {
    background: white;
    padding: 20px;
    border-radius: 16px;
    border-left: 5px solid #299d65;
    box-shadow: 0 4px 14px rgba(0,0,0,0.06);
}
.kpi-label {
    color: #708477;
    font-size: 14px;
}
.kpi-value {
    color: #174b35;
    font-size: 29px;
    font-weight: bold;
}
.section-title {
    color: #174b35;
    font-size: 21px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SAMPLE DATA ----------------
np.random.seed(42)

months = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
]

crops = ["Rice", "Wheat", "Maize", "Sugarcane", "Cotton"]

crop_production = {
    "Rice":  [120, 135, 145, 130, 155, 160, 170, 165, 180, 175, 190, 200],
    "Wheat": [90, 100, 110, 120, 115, 125, 130, 135, 140, 145, 150, 155],
    "Maize": [80, 85, 95, 100, 110, 105, 115, 120, 125, 130, 135, 140],
    "Sugarcane": [150, 155, 160, 170, 175, 180, 185, 190, 195, 200, 210, 220],
    "Cotton": [70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120, 125]
}

records = []

for crop in crops:
    for i, month in enumerate(months):
        records.append({
            "Month": month,
            "Crop": crop,
            "Production": crop_production[crop][i],
            "Rainfall": [45, 50, 60, 35, 40, 110, 180, 200, 160, 100, 55, 35][i],
            "Soil Moisture": [40, 42, 45, 38, 43, 55, 70, 75, 68, 60, 50, 45][i],
            "Temperature": [24, 26, 30, 34, 36, 33, 30, 29, 30, 29, 27, 25][i],
            "Yield": crop_production[crop][i] * 0.75
        })

df = pd.DataFrame(records)

# ---------------- SIDEBAR ----------------
st.sidebar.title("🌿 Agri Dashboard")
st.sidebar.markdown("---")

st.sidebar.subheader("Dashboard Filters")

selected_crop = st.sidebar.multiselect(
    "Select Crop",
    crops,
    default=crops
)

selected_month = st.sidebar.multiselect(
    "Select Month",
    months,
    default=months
)

filtered_df = df[
    (df["Crop"].isin(selected_crop)) &
    (df["Month"].isin(selected_month))
].copy()

if filtered_df.empty:
    st.warning("Please select at least one crop and one month.")
    st.stop()

st.sidebar.markdown("---")
st.sidebar.info("Smart Agriculture Management System")

# ---------------- HEADER ----------------
st.markdown(
    '<div class="main-title">🌱 Smart Agriculture Management</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Monitor crop production, rainfall, soil conditions and agricultural performance.</div>',
    unsafe_allow_html=True
)

st.write("")

# ---------------- KPI CALCULATIONS ----------------
total_production = filtered_df["Production"].sum()
total_yield = filtered_df["Yield"].sum()
avg_moisture = filtered_df["Soil Moisture"].mean()
avg_temperature = filtered_df["Temperature"].mean()

k1, k2, k3, k4 = st.columns(4)

with k1:
    st.markdown(f"""
    <div class="kpi">
        <div class="kpi-label">🌾 Total Production</div>
        <div class="kpi-value">{total_production:,.0f} T</div>
    </div>
    """, unsafe_allow_html=True)

with k2:
    st.markdown(f"""
    <div class="kpi">
        <div class="kpi-label">📈 Total Crop Yield</div>
        <div class="kpi-value">{total_yield:,.0f} T</div>
    </div>
    """, unsafe_allow_html=True)

with k3:
    st.markdown(f"""
    <div class="kpi">
        <div class="kpi-label">💧 Avg Soil Moisture</div>
        <div class="kpi-value">{avg_moisture:.1f}%</div>
    </div>
    """, unsafe_allow_html=True)

with k4:
    st.markdown(f"""
    <div class="kpi">
        <div class="kpi-label">🌡️ Avg Temperature</div>
        <div class="kpi-value">{avg_temperature:.1f}°C</div>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.markdown("---")

# ---------------- CHART 1 & 2 ----------------
left, right = st.columns(2)

with left:
    st.markdown('<div class="section-title">🌾 Crop Production Analysis</div>',
                unsafe_allow_html=True)

    production = filtered_df.groupby("Crop", as_index=False)["Production"].sum()

    fig1 = px.bar(
        production,
        x="Crop",
        y="Production",
        color="Crop",
        text_auto=True,
        template="plotly_white",
        color_discrete_sequence=px.colors.qualitative.Set2
    )

    fig1.update_layout(
        height=350,
        showlegend=False,
        xaxis_title="Crop Type",
        yaxis_title="Production (Tons)"
    )
    st.plotly_chart(fig1, use_container_width=True)

with right:
    st.markdown('<div class="section-title">🌧️ Monthly Rainfall Analysis</div>',
                unsafe_allow_html=True)

    rainfall = filtered_df.groupby("Month", as_index=False)["Rainfall"].mean()
    rainfall["Month"] = pd.Categorical(
        rainfall["Month"], categories=months, ordered=True
    )
    rainfall = rainfall.sort_values("Month")

    fig2 = px.line(
        rainfall,
        x="Month",
        y="Rainfall",
        markers=True,
        template="plotly_white"
    )

    fig2.update_traces(
        line=dict(color="#239B76", width=4),
        marker=dict(size=9)
    )
    fig2.update_layout(height=350, yaxis_title="Rainfall (mm)")
    st.plotly_chart(fig2, use_container_width=True)

# ---------------- CHART 3 & 4 ----------------
left, right = st.columns(2)

with left:
    st.markdown('<div class="section-title">🥧 Crop Distribution</div>',
                unsafe_allow_html=True)

    fig3 = px.pie(
        production,
        names="Crop",
        values="Production",
        hole=0.48,
        color_discrete_sequence=px.colors.qualitative.Pastel
    )

    fig3.update_layout(
        height=350,
        template="plotly_white"
    )
    st.plotly_chart(fig3, use_container_width=True)

with right:
    st.markdown('<div class="section-title">💧 Soil Moisture Monitoring</div>',
                unsafe_allow_html=True)

    moisture = filtered_df.groupby("Month", as_index=False)["Soil Moisture"].mean()
    moisture["Month"] = pd.Categorical(
        moisture["Month"], categories=months, ordered=True
    )
    moisture = moisture.sort_values("Month")

    fig4 = px.area(
        moisture,
        x="Month",
        y="Soil Moisture",
        template="plotly_white"
    )

    fig4.update_traces(
        line_color="#2196A6",
        fillcolor="rgba(33,150,166,0.25)"
    )
    fig4.update_layout(height=350, yaxis_title="Moisture (%)")
    st.plotly_chart(fig4, use_container_width=True)

# ---------------- CHART 5 & 6 ----------------
left, right = st.columns(2)

with left:
    st.markdown('<div class="section-title">🌡️ Temperature Analysis</div>',
                unsafe_allow_html=True)

    temp = filtered_df.groupby("Month", as_index=False)["Temperature"].mean()
    temp["Month"] = pd.Categorical(
        temp["Month"], categories=months, ordered=True
    )
    temp = temp.sort_values("Month")

    fig5 = px.line(
        temp,
        x="Month",
        y="Temperature",
        markers=True,
        template="plotly_white"
    )

    fig5.update_traces(
        line=dict(color="#E67E22", width=4),
        marker=dict(size=8)
    )
    fig5.update_layout(height=350, yaxis_title="Temperature (°C)")
    st.plotly_chart(fig5, use_container_width=True)

with right:
    st.markdown('<div class="section-title">📊 Crop Yield Comparison</div>',
                unsafe_allow_html=True)

    yield_data = filtered_df.groupby("Crop", as_index=False)["Yield"].sum()

    fig6 = px.bar(
        yield_data,
        x="Crop",
        y="Yield",
        color="Crop",
        text_auto=True,
        template="plotly_white",
        color_discrete_sequence=px.colors.qualitative.Bold
    )

    fig6.update_layout(
        height=350,
        showlegend=False,
        yaxis_title="Yield (Tons)"
    )
    st.plotly_chart(fig6, use_container_width=True)

# ---------------- DATA TABLE ----------------
st.markdown("---")
st.markdown('<div class="section-title">📋 Agriculture Data Records</div>',
            unsafe_allow_html=True)

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

# ---------------- DOWNLOAD ----------------
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Agriculture Report",
    data=csv,
    file_name="agriculture_report.csv",
    mime="text/csv"
)

st.markdown("---")
st.markdown(
    "<center>🌱 Smart Agriculture Management System | Data Visualization Dashboard</center>",
    unsafe_allow_html=True
)


