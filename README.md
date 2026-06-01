# 🏭 SCUM DETECTION SYSTEM

A real-time machine learning-powered scum detection system for steel manufacturing processes. This application analyzes industrial sensor data to identify and classify scum levels in molten steel production.

## 🎯 Overview

The SCUM Detection System uses a Random Forest classifier to monitor steel manufacturing processes by analyzing seven key sensor parameters. It provides real-time predictions to help operators maintain optimal process conditions and prevent quality issues.

### Key Features
- **Real-time Detection**: Instantaneous analysis of sensor inputs
- **Three-Class Classification**: No Scum, Low Scum, High Scum
- **Confidence Metrics**: Probability distribution for each prediction
- **Operating Ranges**: Reference table for normal operational parameters
- **Interactive Web UI**: Built with Streamlit for easy monitoring

## 📊 Sensor Parameters

The system analyzes 7 industrial sensor inputs:

| Parameter | Range | Unit |
|-----------|-------|------|
| Temperature | 1440–1560 | °C |
| Viscosity | 2.5–7.0 | Pa·s |
| Density | 6200–7200 | kg/m³ |
| Slag Basicity | 0.8–2.0 | — |
| Oxygen Level | 0.005–0.15 | % |
| Flow Rate | 1.0–3.5 | m/s |
| Vibration | 0.5–4.0 | mm/s |

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd "SCUM DETECTION"
   ```

2. **Create a virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On macOS/Linux
   # or
   venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## 🎮 Usage

Run the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

### How to Use
1. Adjust the sensor parameter sliders to match your current process conditions
2. Click the **"🔍 DETECT SCUM LEVEL"** button
3. View the prediction result and confidence percentages
4. Reference the operating ranges table for process optimization

## 🤖 Model Details

- **Algorithm**: Random Forest Classifier
- **Number of Trees**: 100
- **Training Data**: Synthetically generated based on industrial patterns
- **Classes**:
  - **Class 0**: No Scum (Normal operation)
  - **Class 1**: Low Scum (Monitor closely)
  - **Class 2**: High Scum (Immediate action required)

## 📦 Dependencies

- `streamlit` - Web application framework
- `scikit-learn` - Machine learning library
- `numpy` - Numerical computing
- `pandas` - Data manipulation

See `requirements.txt` for specific versions.

## 🏢 Application Features

### Real-Time Detection
- Instant predictions based on current sensor values
- Color-coded alerts (Green/Yellow/Red)
- Confidence probability display

### Reference Information
- Normal operating ranges for each parameter
- Warning thresholds
- Expandable reference table

### User Interface
- Clean, professional dark theme
- Organized two-column sensor input layout
- Progress bars for confidence metrics
- Responsive design

## 📈 Prediction Output

- ✅ **NO SCUM DETECTED**: Process running normally
- ⚠️ **LOW SCUM DETECTED**: Monitor closely for changes
- 🚨 **HIGH SCUM DETECTED**: Immediate action required

## 🔧 Configuration

To modify the model or sensor ranges, edit the following in `app.py`:
- **Slider ranges**: Adjust the min/max values in `st.slider()` calls
- **Model parameters**: Modify `RandomForestClassifier()` initialization
- **Threshold ranges**: Update values in the reference table

## 📝 License

[Add your license information here]

## 👤 Author

Created for Tata Steel Manufacturing

## 📞 Support

For issues or questions, please contact the development team.

---

**Last Updated**: June 2026
