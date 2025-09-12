import streamlit as st
import requests
import pandas as pd
from difflib import get_close_matches
import speech_recognition as sr

# -------------------------------
# 1. Jharkhand Soil & Crop Dataset
# -------------------------------
soil_df = pd.DataFrame([
    {"District":"Ranchi","pH":5.8,"Nitrogen":40,"Phosphorus":18,"Potassium":25,"Crop":"Rice","Yield":3.0,"Profit":30000,"Sustainability":8},
    {"District":"Dhanbad","pH":6.0,"Nitrogen":35,"Phosphorus":20,"Potassium":28,"Crop":"Maize","Yield":2.5,"Profit":25000,"Sustainability":7},
    {"District":"Jamshedpur","pH":5.5,"Nitrogen":42,"Phosphorus":15,"Potassium":22,"Crop":"Vegetables","Yield":2.0,"Profit":40000,"Sustainability":9},
    {"District":"Bokaro","pH":5.9,"Nitrogen":36,"Phosphorus":17,"Potassium":24,"Crop":"Oilseeds","Yield":2.2,"Profit":22000,"Sustainability":8},
    {"District":"Hazaribagh","pH":6.2,"Nitrogen":38,"Phosphorus":19,"Potassium":27,"Crop":"Wheat","Yield":2.8,"Profit":28000,"Sustainability":7},
    {"District":"Giridih","pH":5.7,"Nitrogen":39,"Phosphorus":17,"Potassium":23,"Crop":"Rice","Yield":3.0,"Profit":30000,"Sustainability":8},
    {"District":"Palamu","pH":6.4,"Nitrogen":44,"Phosphorus":22,"Potassium":30,"Crop":"Maize","Yield":2.5,"Profit":25000,"Sustainability":7},
    {"District":"Garhwa","pH":6.0,"Nitrogen":41,"Phosphorus":18,"Potassium":26,"Crop":"Rice","Yield":3.2,"Profit":32000,"Sustainability":8},
    {"District":"Chatra","pH":5.8,"Nitrogen":39,"Phosphorus":17,"Potassium":24,"Crop":"Pulses","Yield":1.8,"Profit":20000,"Sustainability":9},
    {"District":"Latehar","pH":5.9,"Nitrogen":40,"Phosphorus":19,"Potassium":25,"Crop":"Vegetables","Yield":2.0,"Profit":40000,"Sustainability":9},
    {"District":"Lohardaga","pH":6.1,"Nitrogen":43,"Phosphorus":21,"Potassium":27,"Crop":"Rice","Yield":3.0,"Profit":30000,"Sustainability":8},
    {"District":"Gumla","pH":5.7,"Nitrogen":38,"Phosphorus":18,"Potassium":23,"Crop":"Wheat","Yield":2.8,"Profit":28000,"Sustainability":7},
    {"District":"Simdega","pH":5.6,"Nitrogen":37,"Phosphorus":17,"Potassium":22,"Crop":"Maize","Yield":2.5,"Profit":25000,"Sustainability":7},
    {"District":"Khunti","pH":5.8,"Nitrogen":39,"Phosphorus":18,"Potassium":24,"Crop":"Pulses","Yield":1.8,"Profit":20000,"Sustainability":9},
    {"District":"Saraikela Kharsawan","pH":6.3,"Nitrogen":45,"Phosphorus":23,"Potassium":29,"Crop":"Vegetables","Yield":2.0,"Profit":40000,"Sustainability":9},
    {"District":"East Singhbhum","pH":6.1,"Nitrogen":42,"Phosphorus":20,"Potassium":28,"Crop":"Rice","Yield":3.2,"Profit":32000,"Sustainability":8},
    {"District":"West Singhbhum","pH":5.9,"Nitrogen":40,"Phosphorus":19,"Potassium":25,"Crop":"Maize","Yield":2.5,"Profit":25000,"Sustainability":7},
    {"District":"Deoghar","pH":6.2,"Nitrogen":44,"Phosphorus":21,"Potassium":28,"Crop":"Wheat","Yield":2.8,"Profit":28000,"Sustainability":7},
    {"District":"Dumka","pH":5.8,"Nitrogen":39,"Phosphorus":18,"Potassium":24,"Crop":"Rice","Yield":3.0,"Profit":30000,"Sustainability":8},
    {"District":"Jamtara","pH":5.9,"Nitrogen":40,"Phosphorus":19,"Potassium":25,"Crop":"Maize","Yield":2.5,"Profit":25000,"Sustainability":7},
    {"District":"Pakur","pH":5.7,"Nitrogen":38,"Phosphorus":17,"Potassium":23,"Crop":"Pulses","Yield":1.8,"Profit":20000,"Sustainability":9},
    {"District":"Sahebganj","pH":6.4,"Nitrogen":46,"Phosphorus":22,"Potassium":30,"Crop":"Vegetables","Yield":2.0,"Profit":40000,"Sustainability":9},
    {"District":"Godda","pH":6.0,"Nitrogen":41,"Phosphorus":19,"Potassium":26,"Crop":"Rice","Yield":3.2,"Profit":32000,"Sustainability":8},
    {"District":"Koderma","pH":6.1,"Nitrogen":42,"Phosphorus":20,"Potassium":27,"Crop":"Maize","Yield":2.5,"Profit":25000,"Sustainability":7},
    {"District":"Ramgarh","pH":5.9,"Nitrogen":40,"Phosphorus":19,"Potassium":25,"Crop":"Rice","Yield":3.0,"Profit":30000,"Sustainability":8},
])

# -------------------------------
# 2. District Coordinates
# -------------------------------
district_coords = {
    'Ranchi': (23.3441, 85.3096),
    'Dhanbad': (23.7957, 86.4304),
    'Jamshedpur': (22.8046, 86.2029),
    'Bokaro': (23.6693, 86.1510),
    'Hazaribagh': (23.9965, 85.3611),
    'Giridih': (24.2, 86.3),
    'Palamu': (23.6, 84.5),
    'Garhwa': (24.2, 83.9),
    'Chatra': (23.5, 84.8),
    'Latehar': (23.7, 84.6),
    'Lohardaga': (23.4, 84.7),
    'Gumla': (23.0, 84.5),
    'Simdega': (22.6, 84.6),
    'Khunti': (23.1, 85.3),
    'Saraikela Kharsawan': (22.9, 86.1),
    'East Singhbhum': (22.7, 86.2),
    'West Singhbhum': (22.5, 85.9),
    'Deoghar': (24.5, 86.7),
    'Dumka': (24.3, 87.2),
    'Jamtara': (24.2, 86.8),
    'Pakur': (25.6, 87.6),
    'Sahebganj': (25.2, 87.6),
    'Godda': (25.3, 87.2),
    'Koderma': (24.5, 85.6),
    'Ramgarh': (23.6, 85.5),
}

# -------------------------------
# 3. Weather Function
# -------------------------------
OWM_API_KEY = "3bb9285b60c0a8cef2d072b2f4977605"

def get_weather_data(lat, lon):
    url = f"http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={OWM_API_KEY}&units=metric"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        w = response.json()
        return {
            "Temperature": w["main"]["temp"],
            "Humidity": w["main"]["humidity"],
            "Rainfall": w.get("rain", {}).get("1h", 0)
        }
    except:
         return {"Temperature 🌡️":"25 °C","Humidity 💧":"70 %","Rainfall ☔":"0 mm"}

# -------------------------------
# 4. Crop Rotation
# -------------------------------
crop_rotation = {
    "Rice": "Maize",
    "Maize": "Wheat",
    "Wheat": "Pulses",
    "Pulses": "Rice",
    "Vegetables": "Rice",
    "Oilseeds": "Pulses"
}

# -------------------------------
# 5. Streamlit UI
# -------------------------------
# -------------------------------
# 5. Streamlit UI (Stylish)
# -------------------------------
st.set_page_config(page_title="🌾 Jharkhand Crop Advisor", layout="centered")

# Title with description
st.markdown(
    """
    <h1 style="text-align:center; color:#2E8B57; font-size: 40px;">
        🌾 Jharkhand Crop Advisor
    </h1>
    <p style="text-align:center; font-size:18px; color:gray;">
        Get smart recommendations for crops based on soil & weather data of your district 🌱
    </p>
    <hr style="border:1px solid #2E8B57;">
    """,
    unsafe_allow_html=True
)
# Input method selection
st.markdown("### 🔹 Enter Your District")
district = st.text_input("🏙️ Enter your district:")


           
# -------------------------------
# 6. Process District (Stylish output)
# -------------------------------
if district:
    all_districts = list(soil_df["District"])
    match = get_close_matches(district, all_districts, n=1, cutoff=0.6)
    if match:
        district = match[0]
    else:
        st.warning("⚠️ District not found. Defaulting to Ranchi.")
        district = "Ranchi"

    soil_data_row = soil_df[soil_df["District"] == district].iloc[0]
    soil_data = {
        "pH": soil_data_row["pH"],
        "Nitrogen": soil_data_row["Nitrogen"],
        "Phosphorus": soil_data_row["Phosphorus"],
        "Potassium": soil_data_row["Potassium"]
    }

    lat, lon = district_coords.get(district, (23.3441, 85.3096))
    weather_data = get_weather_data(lat, lon)

    crop = soil_data_row["Crop"]
    yield_est = soil_data_row["Yield"]
    profit = soil_data_row["Profit"]
    sustainability = soil_data_row["Sustainability"]
    next_crop = crop_rotation.get(crop, "Rice")

    st.markdown(f"## 🌱 Crop Recommendation for **{district}**")

    # Show results in columns like cards
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### 🧪 Soil Data")
        st.json(soil_data)

    with col2:
        st.markdown("### ☁️ Weather Data")
        st.json(weather_data)

    # Crop Recommendation Card
    st.markdown(
    f"""
<div style="background: linear-gradient(135deg, #ffcccc, #ff6666); 
            padding:20px; 
            border-radius:15px; 
            margin-top:20px; 
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);">
    <h3 style="color:white; text-shadow:1px 1px 2px black;">
        🌾 Recommended Crop: <b>{crop}</b>
    </h3>
    <p><b>📊 Expected Yield:</b> {yield_est} tons/acre</p>
    <p><b>💰 Estimated Profit:</b> ₹{profit}/acre</p>
    <p><b>♻️ Sustainability Score:</b> {sustainability}/10</p>
    <p><b>🔄 Next Crop Rotation:</b> {next_crop}</p>
</div>
""",
    unsafe_allow_html=True
)
# -------------------------------
# 7. District Map Visualization
# -------------------------------
import pydeck as pdk

if district:
    lat, lon = district_coords.get(district, (23.3441, 85.3096))

    st.markdown("## 🗺️ District Location on Map")

    # Map layer with district marker
    layer = pdk.Layer(
        "ScatterplotLayer",
        data=pd.DataFrame([{"lat": lat, "lon": lon, "district": district}]),
        get_position=["lon", "lat"],
        get_color=[46, 139, 87],  # Green marker
        get_radius=40000,  # marker size
        pickable=True,
    )

    # Map view state
    view_state = pdk.ViewState(
        latitude=lat,
        longitude=lon,
        zoom=6,
        pitch=0,
    )

    # Render map
    st.pydeck_chart(
        pdk.Deck(
            map_style="mapbox://styles/mapbox/light-v9",
            initial_view_state=view_state,
            layers=[layer],
            tooltip={"text": "📍 {district}"}
        )
    )


