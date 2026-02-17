import streamlit as st
import joblib
import numpy as np
import time
import os

# Page configuration
st.set_page_config(
    page_title="Heart Disease Prediction",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load the model
@st.cache_resource
def load_model():
    try:
        model_path = os.path.join(os.path.dirname(__file__), "..", "Model", "best_heart_disease_model.pkl")
        model = joblib.load(model_path)
        return model
    except Exception as e:
        st.error(f"Error loading model: {e}")
        return None

model = load_model()

# Custom CSS for modern styling
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    .content-box {
        background: white;
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin-bottom: 2rem;
    }
    h1 {
        color: #2d3748;
        text-align: center;
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
    }
    .subtitle {
        text-align: center;
        color: #64748b;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    .info-box {
        background: #f0f9ff;
        padding: 1rem;
        border-left: 4px solid #3b82f6;
        border-radius: 5px;
        margin: 1rem 0;
    }
    .warning-box {
        background: #fef3c7;
        padding: 1rem;
        border-left: 4px solid #f59e0b;
        border-radius: 5px;
        margin: 1rem 0;
    }
    .result-positive {
        background: #fee2e2;
        padding: 2rem;
        border-radius: 10px;
        border: 2px solid #ef4444;
        text-align: center;
        font-size: 1.2rem;
        color: #991b1b;
    }
    .result-negative {
        background: #d1fae5;
        padding: 2rem;
        border-radius: 10px;
        border: 2px solid #10b981;
        text-align: center;
        font-size: 1.2rem;
        color: #065f46;
    }
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #4a5568 0%, #2d3748 100%);
        color: white;
        padding: 0.75rem 2rem;
        font-size: 1.1rem;
        border: none;
        border-radius: 10px;
        font-weight: 600;
        transition: transform 0.2s;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0, 0, 0, 0.15);
    }
    .section-header {
        color: #4a5568;
        font-size: 1.3rem;
        font-weight: 600;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
        border-bottom: 2px solid #e2e8f0;
        padding-bottom: 0.5rem;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown("<h1>❤️ Heart Disease Prediction System</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Get insights about your heart health using advanced machine learning</p>", unsafe_allow_html=True)

# Disclaimer
st.markdown("""
    <div class='warning-box'>
        <strong>⚠️ Medical Disclaimer:</strong> This tool is for educational and informational purposes only. 
        It is NOT a substitute for professional medical advice, diagnosis, or treatment. 
        Always consult with a qualified healthcare provider for medical concerns.
    </div>
""", unsafe_allow_html=True)

# Sidebar with information
with st.sidebar:
    st.header("ℹ️ About This Tool")
    st.write("""
    This application uses machine learning to assess heart disease risk based on clinical parameters.
    
    **How it works:**
    1. Enter your health metrics
    2. Click 'Predict Risk'
    3. Get instant risk assessment
    
    **What you need:**
    - Recent medical test results
    - Accurate health measurements
    - 5 minutes of your time
    """)
    
    st.divider()
    
    st.header("📊 Understanding Results")
    st.write("""
    - **Low Risk**: Continue healthy habits
    - **High Risk**: Consult a cardiologist
    
    Remember: This is a screening tool, not a diagnosis.
    """)

# Main content in columns
col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("<div class='section-header'>👤 Personal Information</div>", unsafe_allow_html=True)
    
    age = st.slider("Age (years)", 1, 120, 50, 
                    help="Your current age in years")
    
    sex = st.radio(
        "Biological Sex",
        options=[0, 1],
        format_func=lambda x: "Female" if x == 0 else "Male",
        horizontal=True,
        help="Biological sex affects heart disease risk patterns"
    )
    
    st.markdown("<div class='section-header'>💓 Heart Symptoms</div>", unsafe_allow_html=True)
    
    chest_pain_descriptions = {
        0: "Typical Angina - Classic heart-related chest pain",
        1: "Atypical Angina - Unusual chest discomfort",
        2: "Non-Anginal Pain - Not heart-related",
        3: "Asymptomatic - No chest pain"
    }
    chest_pain_type = st.selectbox(
        "Chest Pain Type",
        options=[0, 1, 2, 3],
        format_func=lambda x: chest_pain_descriptions[x],
        help="Type of chest pain experienced"
    )
    
    exercise_angina = st.radio(
        "Exercise-Induced Chest Pain (Angina)",
        options=[0, 1],
        format_func=lambda x: "No" if x == 0 else "Yes",
        horizontal=True,
        help="Do you experience chest pain during physical activity?"
    )
    
    st.markdown("<div class='section-header'>🩺 Blood Pressure & Circulation</div>", unsafe_allow_html=True)
    
    resting_bp = st.number_input(
        "Resting Blood Pressure (mm Hg)",
        min_value=80,
        max_value=220,
        value=120,
        help="Normal range: 90-120 mm Hg (systolic)"
    )
    st.caption("💡 Measured when you're at rest")
    
    num_vessels = st.selectbox(
        "Number of Major Blood Vessels Colored by Fluoroscopy",
        options=[0, 1, 2, 3],
        format_func=lambda x: f"{x} vessel(s)",
        help="Number of major vessels visible in fluoroscopy (0-3)"
    )

with col2:
    st.markdown("<div class='section-header'>🧪 Lab Test Results</div>", unsafe_allow_html=True)
    
    cholesterol = st.number_input(
        "Serum Cholesterol (mg/dl)",
        min_value=100,
        max_value=600,
        value=200,
        help="Normal range: Less than 200 mg/dl"
    )
    st.caption("💡 Measured through blood test")
    
    fasting_bs = st.radio(
        "Fasting Blood Sugar > 120 mg/dl",
        options=[0, 1],
        format_func=lambda x: "No (Normal)" if x == 0 else "Yes (High)",
        horizontal=True,
        help="Blood sugar after 8 hours of fasting"
    )
    
    thal_descriptions = {
        0: "Normal",
        1: "Fixed Defect",
        2: "Reversible Defect",
        3: "Not Described"
    }
    thal = st.selectbox(
        "Thalassemia (Blood Disorder)",
        options=[0, 1, 2, 3],
        format_func=lambda x: thal_descriptions[x],
        help="Results from thalassemia blood test"
    )
    
    st.markdown("<div class='section-header'>📈 ECG & Heart Rate</div>", unsafe_allow_html=True)
    
    ecg_descriptions = {
        0: "Normal",
        1: "ST-T Wave Abnormality",
        2: "Left Ventricular Hypertrophy"
    }
    resting_ecg = st.selectbox(
        "Resting ECG Results",
        options=[0, 1, 2],
        format_func=lambda x: ecg_descriptions[x],
        help="Electrocardiogram results at rest"
    )
    
    max_hr = st.slider(
        "Maximum Heart Rate Achieved",
        min_value=60,
        max_value=220,
        value=150,
        help="Highest heart rate during exercise test"
    )
    st.caption("💡 Usually measured during stress test")
    
    st_depression = st.number_input(
        "ST Depression (Exercise vs Rest)",
        min_value=0.0,
        max_value=10.0,
        value=0.0,
        step=0.1,
        help="ST segment depression on ECG"
    )
    
    slope_descriptions = {
        0: "Upsloping - Better prognosis",
        1: "Flat - Moderate concern",
        2: "Downsloping - Higher concern"
    }
    st_slope = st.selectbox(
        "ST Segment Slope",
        options=[0, 1, 2],
        format_func=lambda x: slope_descriptions[x],
        help="Slope of peak exercise ST segment"
    )

# Prediction section
st.divider()
st.markdown("<div class='section-header'>🔍 Get Your Risk Assessment</div>", unsafe_allow_html=True)

col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
with col_btn2:
    predict_button = st.button("🔮 Predict Heart Disease Risk", use_container_width=True)

if predict_button:
    if model is None:
        st.error("❌ Model not loaded. Please check if the model file exists.")
    else:
        with st.spinner("🔄 Analyzing your health data..."):
            time.sleep(1)  # Simulating processing time
            
            try:
                # Prepare input features
                features = np.array([[
                    age,
                    sex,
                    chest_pain_type,
                    resting_bp,
                    cholesterol,
                    fasting_bs,
                    resting_ecg,
                    max_hr,
                    exercise_angina,
                    st_depression,
                    st_slope,
                    num_vessels,
                    thal
                ]])
                
                # Make prediction
                prediction = model.predict(features)[0]
                
                # Display result
                if prediction == 1:
                    # Heart disease detected
                    st.markdown(f"""
                        <div class='result-positive'>
                            <h2>⚠️ Heart Disease Detected</h2>
                            <hr>
                            <p><strong>Recommended Actions:</strong></p>
                            <ul style='text-align: left; display: inline-block;'>
                                <li>Schedule an appointment with a cardiologist</li>
                                <li>Discuss these results with your doctor</li>
                                <li>Consider additional diagnostic tests</li>
                                <li>Maintain or adopt heart-healthy lifestyle habits</li>
                            </ul>
                        </div>
                    """, unsafe_allow_html=True)
                else:
                    # No heart disease
                    st.balloons()
                    st.markdown(f"""
                        <div class='result-negative'>
                            <h2>✅ No Heart Disease Detected</h2>
                            <hr>
                            <p><strong>Great news! Your heart appears healthy. Keep maintaining your lifestyle!</strong></p>
                        </div>
                    """, unsafe_allow_html=True)
                
                # Additional information
                with st.expander("📋 Your Submitted Data Summary"):
                    summary_col1, summary_col2 = st.columns(2)
                    with summary_col1:
                        st.write("**Personal Info:**")
                        st.write(f"- Age: {age} years")
                        st.write(f"- Sex: {'Male' if sex == 1 else 'Female'}")
                        st.write(f"- Chest Pain: {chest_pain_descriptions[chest_pain_type]}")
                        st.write(f"- Exercise Angina: {'Yes' if exercise_angina == 1 else 'No'}")
                    
                    with summary_col2:
                        st.write("**Test Results:**")
                        st.write(f"- Blood Pressure: {resting_bp} mm Hg")
                        st.write(f"- Cholesterol: {cholesterol} mg/dl")
                        st.write(f"- Max Heart Rate: {max_hr} bpm")
                        st.write(f"- ST Depression: {st_depression}")
                        
            except Exception as e:
                st.error(f"❌ An error occurred during prediction: {str(e)}")

# Footer
st.divider()
st.markdown("""
    <div style='text-align: center; color: #64748b; padding: 2rem;'>
        <p><strong>Heart Disease Prediction System</strong> | Powered by Machine Learning</p>
        <p style='font-size: 0.9rem;'>Always consult healthcare professionals for medical advice</p>
    </div>
""", unsafe_allow_html=True)
