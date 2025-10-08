import streamlit as st
import pandas as pd
import requests
import plotly.express as px

API_URL = "http://127.0.0.1:5000"

st.set_page_config(page_title="🌦 India Weather Dashboard", layout="wide")
st.title("IndiClime Insights")

# Fetch weather button
col1, col2 = st.columns([1, 2])
if col1.button("🌤 Fetch Latest Weather Data"):
    res = requests.get(f"{API_URL}/fetch_weather")
    if res.status_code == 200:
        st.success("✅ Weather data updated successfully!")

# Fetch existing data
res = requests.get(f"{API_URL}/get_weather")
if res.status_code == 200 and len(res.json()) > 0:
    data = pd.DataFrame(res.json())
    st.success(f"Fetched {len(data)} cities successfully!")
else:
    st.warning("⚠️ No data available. Click 'Fetch Latest Weather Data' to begin.")
    st.stop()

# 📋 Display data table
st.dataframe(data)

# --- Charts Section ---
st.markdown("## 📊 Weather Insights Across Indian Cities")

colA, colB = st.columns(2)
with colA:
    fig_temp = px.bar(
        data,
        x="city",
        y="temperature",
        title="🌡 Temperature by City",
        color="temperature",
        color_continuous_scale="thermal"
    )
    st.plotly_chart(fig_temp, use_container_width=True)

with colB:
    fig_humid = px.bar(
        data,
        x="city",
        y="humidity",
        title="💧 Humidity by City",
        color="humidity",
        color_continuous_scale="blues"
    )
    st.plotly_chart(fig_humid, use_container_width=True)

colC, colD = st.columns(2)
with colC:
    fig_desc = px.pie(
        data,
        names="description",
        title="☁️ Weather Condition Distribution"
    )
    st.plotly_chart(fig_desc, use_container_width=True)

with colD:
    fig_wind = px.histogram(
        data,
        x="wind_speed",
        nbins=10,
        title="🌬 Wind Speed Distribution",
        color_discrete_sequence=["#00b4d8"]
    )
    st.plotly_chart(fig_wind, use_container_width=True)

# 🌡 Temperature vs Humidity
st.markdown("## 🌡 Temperature vs Humidity Scatter Plot")
fig_scatter = px.scatter(
    data,
    x="temperature",
    y="humidity",
    color="description",
    size="pressure",
    hover_name="city",
    title="City-wise Temperature & Humidity Correlation"
)
st.plotly_chart(fig_scatter, use_container_width=True)

# --- 🌍 India Map Visualization ---
st.markdown("## 🗺️ India Weather Map")

# Add approximate lat-long for major Indian cities
city_coords = {
    "Delhi": [28.6139, 77.2090], "Mumbai": [19.0760, 72.8777], "Chennai": [13.0827, 80.2707],
    "Kolkata": [22.5726, 88.3639], "Bangalore": [12.9716, 77.5946], "Hyderabad": [17.3850, 78.4867],
    "Pune": [18.5204, 73.8567], "Ahmedabad": [23.0225, 72.5714], "Jaipur": [26.9124, 75.7873],
    "Lucknow": [26.8467, 80.9462], "Indore": [22.7196, 75.8577], "Bhopal": [23.2599, 77.4126],
    "Chandigarh": [30.7333, 76.7794], "Surat": [21.1702, 72.8311], "Nagpur": [21.1458, 79.0882],
    "Patna": [25.5941, 85.1376], "Varanasi": [25.3176, 82.9739], "Visakhapatnam": [17.6868, 83.2185],
    "Vijayawada": [16.5062, 80.6480], "Coimbatore": [11.0168, 76.9558], "Madurai": [9.9252, 78.1198],
    "Amritsar": [31.6340, 74.8723], "Kanpur": [26.4499, 80.3319], "Thiruvananthapuram": [8.5241, 76.9366],
    "Raipur": [21.2514, 81.6296], "Ranchi": [23.3441, 85.3096], "Jodhpur": [26.2389, 73.0243],
    "Agra": [27.1767, 78.0081], "Meerut": [28.9845, 77.7064], "Nashik": [19.9975, 73.7898],
    "Dehradun": [30.3165, 78.0322], "Mysuru": [12.2958, 76.6394], "Udaipur": [24.5854, 73.7125]
}

# Add coordinates to data
data["lat"] = data["city"].map(lambda x: city_coords.get(x, [0, 0])[0])
data["lon"] = data["city"].map(lambda x: city_coords.get(x, [0, 0])[1])

fig_map = px.scatter_geo(
    data,
    lat="lat",
    lon="lon",
    text="city",
    size="humidity",
    color="temperature",
    color_continuous_scale="turbo",
    projection="natural earth",
    title="🌍 Real-Time Weather Map of India",
    hover_name="city",
    hover_data=["temperature", "humidity", "description"]
)
fig_map.update_geos(
    scope="asia",
    center=dict(lat=22.0, lon=78.0),
    projection_scale=6,
    visible=False
)
st.plotly_chart(fig_map, use_container_width=True)

# --- Statistics ---
st.markdown("## 📈 Key Weather Statistics")
col1, col2, col3 = st.columns(3)
col1.metric("Avg Temperature (°C)", round(data["temperature"].mean(), 2))
col2.metric("Max Temperature (°C)", round(data["temperature"].max(), 2))
col3.metric("Min Temperature (°C)", round(data["temperature"].min(), 2))
