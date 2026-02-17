# ❤️ Heart Disease Prediction System

A machine learning-powered web application that predicts the risk of heart disease based on clinical parameters. This project uses a trained ML model with an intuitive Streamlit frontend for easy interaction.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🌟 Features

- **User-Friendly Interface**: Clean, modern UI with clear labels and descriptions
- **Real-time Predictions**: Instant heart disease risk assessment
- **Medical Guidance**: Provides recommendations based on prediction results
- **Responsive Design**: Works seamlessly on desktop and mobile devices
- **Educational Tool**: Helps users understand their heart health metrics



## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/Sayedani-29/heart-disease-prediction.git
cd heart-disease-prediction
```

2. **Create a virtual environment** (recommended)
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the FastAPI backend**
```bash
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`

5. **Run the Streamlit frontend** (in a new terminal)
```bash
streamlit run streamlit_app_improved.py
```

The app will open in your browser at `http://localhost:8501`

## 📁 Project Structure

```
heart-disease-prediction/
│
├── best_heart_disease_model.pkl    # Trained ML model
├── main.py                          # FastAPI backend (create this)
├── streamlit_app_improved.py        # Streamlit frontend
├── requirements.txt                 # Project dependencies
├── README.md                        # Project documentation
├── .gitignore                       # Git ignore file
│
├── data/                            # Dataset folder (optional)
│   └── heart_disease_data.csv
│
├── notebooks/                       # Jupyter notebooks (optional)
│   └── model_training.ipynb
│
└── screenshots/                     # App screenshots
    ├── main-interface.png
    └── results.png
```

## 🔧 Usage

### Input Parameters

The application requires the following health metrics:

**Personal Information:**
- Age (years)
- Biological Sex (Female/Male)

**Heart Symptoms:**
- Chest Pain Type (Typical Angina, Atypical Angina, Non-Anginal Pain, Asymptomatic)
- Exercise-Induced Chest Pain (Yes/No)

**Blood Pressure & Circulation:**
- Resting Blood Pressure (mm Hg)
- Number of Major Blood Vessels (0-3)

**Lab Test Results:**
- Serum Cholesterol (mg/dl)
- Fasting Blood Sugar (Normal/High)
- Thalassemia (Normal, Fixed Defect, Reversible Defect)

**ECG & Heart Rate:**
- Resting ECG Results (Normal, ST-T Wave Abnormality, Left Ventricular Hypertrophy)
- Maximum Heart Rate Achieved
- ST Depression
- ST Segment Slope (Upsloping, Flat, Downsloping)

### Interpreting Results

- **✅ No Heart Disease Detected**: Low risk - continue maintaining healthy lifestyle habits
- **⚠️ Heart Disease Detected**: Higher risk - consult with a cardiologist for further evaluation

## 🧠 Model Information

The prediction model is trained on clinical heart disease data using machine learning algorithms. The model has been serialized and saved as `best_heart_disease_model.pkl`.

**Features used for prediction:**
- Age, Sex, Chest Pain Type
- Resting Blood Pressure, Cholesterol, Fasting Blood Sugar
- Resting ECG, Max Heart Rate, Exercise Angina
- ST Depression, ST Slope, Number of Vessels, Thalassemia

## 🛠️ API Endpoints

### POST `/predict`

Predicts heart disease risk based on input parameters.

**Request Body:**
```json
{
  "age": 50,
  "sex": 1,
  "chest_pain_type": 0,
  "resting_blood_pressure": 120,
  "cholesterol": 200,
  "fasting_blood_sugar": 0,
  "resting_ecg": 0,
  "max_heart_rate": 150,
  "exercise_induced_angina": 0,
  "st_depression": 0.0,
  "st_slope": 1,
  "num_major_vessels": 0,
  "thalassemia": 2
}
```

**Response:**
```json
{
  "prediction": "No Heart Disease"
}
```

## ⚠️ Medical Disclaimer

**IMPORTANT:** This application is for educational and informational purposes only. It is NOT a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

Your Name
- GitHub: [Sayedani](https://github.com/Sayedani-29)

## 🙏 Acknowledgments

- Dataset source: [UCI Machine Learning Repository - Heart Disease Dataset](https://archive.ics.uci.edu/ml/datasets/heart+disease)
- Streamlit for the amazing web framework
- FastAPI for the robust API framework

## 📧 Contact

For questions or suggestions, please open an issue or contact [dsay04@gmail.com]

---

⭐ If you found this project helpful, please consider giving it a star!
