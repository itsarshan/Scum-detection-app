import streamlit as st
import numpy as np
import pickle
from sklearn.ensemble import RandomForestClassifier

# Train model directly (no pkl file needed)
@st.cache_resource
def train_model():
    np.random.seed(42)
    n = 1000
    data = []
    for _ in range(n):
        import random
        label = random.choices([0,1,2], weights=[50,30,20])[0]
        if label == 0:
            row = [
                np.random.normal(1520,10),
                np.random.normal(3.5,0.2),
                np.random.normal(7000,50),
                np.random.normal(1.1,0.05),
                np.random.normal(0.02,0.005),
                np.random.normal(2.5,0.1),
                np.random.normal(1.2,0.1)
            ]
        elif label == 1:
            row = [
                np.random.normal(1490,15),
                np.random.normal(4.2,0.3),
                np.random.normal(6800,80),
                np.random.normal(1.3,0.08),
                np.random.normal(0.05,0.01),
                np.random.normal(2.1,0.15),
                np.random.normal(1.8,0.2)
            ]
        else:
            row = [
                np.random.normal(1460,20),
                np.random.normal(5.5,0.5),
                np.random.normal(6500,100),
                np.random.normal(1.6,0.1),
                np.random.normal(0.09,0.02),
                np.random.normal(1.6,0.2),
                np.random.normal(2.8,0.3)
            ]
        data.append(row + [label])

    import pandas as pd
    df = pd.DataFrame(data, columns=[
        'temp','visc','dens','slag','oxy','flow','vib','label'
    ])
    X = df.drop('label', axis=1)
    y = df['label']
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)
    return model

model = train_model()

# UI
st.set_page_config(page_title="Scum Detection — Tata Steel", page_icon="🏭")

st.markdown("""
<style>
.stApp { background-color: #0a0f1e; color: #e0e0e0; }
h1 { color: #f97316; font-family: monospace; }
</style>
""", unsafe_allow_html=True)

st.title("🏭 SCUM DETECTION SYSTEM")
st.caption("Steel Manufacturing · Real-Time Sensor Analysis · ML Powered")
st.divider()

st.subheader("⚙️ Sensor Input Parameters")

col1, col2 = st.columns(2)

with col1:
    temp  = st.slider("🌡️ Temperature (°C)", 1440.0, 1560.0, 1520.0)
    visc  = st.slider("💧 Viscosity (Pa·s)", 2.5, 7.0, 3.5)
    dens  = st.slider("⚖️ Density (kg/m³)", 6200.0, 7200.0, 7000.0)
    slag  = st.slider("🧪 Slag Basicity", 0.8, 2.0, 1.1)

with col2:
    oxy   = st.slider("💨 Oxygen Level (%)", 0.005, 0.15, 0.02)
    flow  = st.slider("🌊 Flow Rate (m/s)", 1.0, 3.5, 2.5)
    vib   = st.slider("📳 Vibration (mm/s)", 0.5, 4.0, 1.2)

st.divider()

if st.button("🔍 DETECT SCUM LEVEL", use_container_width=True):
    inp = np.array([[temp, visc, dens, slag, oxy, flow, vib]])
    pred = model.predict(inp)[0]
    prob = model.predict_proba(inp)[0]

    if pred == 0:
        st.success("✅ NO SCUM DETECTED — Process running normally")
    elif pred == 1:
        st.warning("⚠️ LOW SCUM DETECTED — Monitor closely")
    else:
        st.error("🚨 HIGH SCUM DETECTED — Immediate action required!")

    st.subheader("📊 Confidence")
    labels = ['No Scum','Low Scum','High Scum']
    for l, p in zip(labels, prob):
        st.progress(float(p), text=f"{l}: {p*100:.1f}%")

with st.expander("📋 Normal Operating Ranges"):
    st.table({
        "Parameter":  ["Temperature","Viscosity","Density","Slag Basicity","Oxygen","Flow Rate","Vibration"],
        "Normal Range": ["1500–1540°C","3.0–4.0 Pa·s","6900–7100 kg/m³","1.0–1.2","0.01–0.03%","2.3–2.7 m/s","1.0–1.5 mm/s"],
        "Warning":    ["<1480°C",">4.5 Pa·s","<6700 kg/m³",">1.4",">0.06%","<1.9 m/s",">2.0 mm/s"]
    })