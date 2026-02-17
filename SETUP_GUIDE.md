# Setup Guide

Complete step-by-step guide to set up the Heart Disease Prediction System.

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Installation](#installation)
3. [Configuration](#configuration)
4. [Running the Application](#running-the-application)
5. [Troubleshooting](#troubleshooting)

---

## Prerequisites

### System Requirements
- **Operating System**: Windows 10/11, macOS 10.14+, or Linux
- **Python**: Version 3.8 or higher
- **RAM**: Minimum 4GB (8GB recommended)
- **Disk Space**: At least 500MB free space

### Required Software
1. **Python 3.8+**
   - Download from [python.org](https://www.python.org/downloads/)
   - During installation on Windows, check "Add Python to PATH"

2. **pip** (usually comes with Python)
   - Verify: `pip --version`

3. **Git** (optional, for cloning)
   - Download from [git-scm.com](https://git-scm.com/)

---

## Installation

### Step 1: Get the Code

**Option A: Clone with Git**
```bash
git clone https://github.com/Sayedani-29/heart-disease-analysis.git
cd heart-disease-prediction
```

**Option B: Download ZIP**
1. Go to the GitHub repository
2. Click "Code" → "Download ZIP"
3. Extract the ZIP file
4. Open terminal/command prompt in the extracted folder

### Step 2: Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` at the start of your command line.

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Streamlit (Frontend framework)
- FastAPI (Backend framework)
- Uvicorn (ASGI server)
- Scikit-learn (Machine learning)
- And other required packages

**Installation may take 2-5 minutes depending on your internet speed.**

---

## Configuration

### Verify Model File

Ensure `best_heart_disease_model.pkl` is in the project root directory:

```
heart-disease-prediction/
├── best_heart_disease_model.pkl 
├── main.py
├── streamlit_app_improved.py
└── requirements.txt
```

If missing, you'll need to:
1. Train a model, or
2. Download the pre-trained model 

### Port Configuration (Optional)

**Default Ports:**
- Backend API: `http://127.0.0.1:8000`
- Frontend: `http://localhost:8501`

**To change ports:**

Edit `streamlit_app_improved.py` line ~304:
```python
response = requests.post("http://127.0.0.1:8000/predict", json=data)
```

Edit `main.py` last line:
```python
uvicorn.run(app, host="0.0.0.0", port=8000)  # Change 8000 to your port
```

---

## Running the Application

### Step 1: Start the Backend API

Open a terminal/command prompt and run:

```bash
# Make sure virtual environment is activated
uvicorn main:app --reload
```

**Expected Output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
✅ Model loaded successfully
```

**Keep this terminal open!**

### Step 2: Start the Frontend

Open a **NEW** terminal/command prompt and run:

```bash
# Navigate to project directory
cd path/to/heart-disease-prediction

# Activate virtual environment
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate

# Run Streamlit
streamlit run streamlit_app_improved.py
```

**Expected Output:**
```
You can now view your Streamlit app in your browser.

Local URL: http://localhost:8501
Network URL: http://192.168.x.x:8501
```

### Step 3: Access the Application

Your default web browser should open automatically to `http://localhost:8501`

If not, manually open your browser and go to: `http://localhost:8501`

---

## Testing the Application

### Quick Test

1. **Fill in sample data:**
   - Age: 50
   - Sex: Male
   - Chest Pain Type: Typical Angina
   - Resting BP: 120
   - Cholesterol: 200
   - All other fields: Use default values

2. **Click "Predict Heart Disease Risk"**

3. **Verify response:**
   - Should see either "Heart Disease Detected" or "No Heart Disease Detected"
   - Result should appear within 1-2 seconds

### API Test

Test the backend directly:

```bash
curl -X POST "http://127.0.0.1:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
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
  }'
```

---

## Troubleshooting

### Issue: "Model not found"

**Error:** `FileNotFoundError: best_heart_disease_model.pkl`

**Solution:**
- Ensure the model file is in the same directory as `main.py`
- Check file name spelling (case-sensitive on macOS/Linux)

### Issue: "Port already in use"

**Error:** `OSError: [Errno 48] Address already in use`

**Solution:**
1. Kill process using the port:
   - Windows: `netstat -ano | findstr :8000` then `taskkill /PID <PID> /F`
   - macOS/Linux: `lsof -ti:8000 | xargs kill -9`
2. Or change the port number in configuration

### Issue: "Connection refused"

**Error:** `requests.exceptions.ConnectionError`

**Solution:**
- Ensure backend API is running
- Check the API URL in `streamlit_app_improved.py`
- Verify firewall isn't blocking the connection

### Issue: "Module not found"

**Error:** `ModuleNotFoundError: No module named 'streamlit'`

**Solution:**
1. Activate virtual environment
2. Re-run: `pip install -r requirements.txt`

### Issue: Virtual environment not activating

**Windows PowerShell:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
venv\Scripts\Activate.ps1
```

**macOS/Linux permissions:**
```bash
chmod +x venv/bin/activate
source venv/bin/activate
```

### Issue: Streamlit shows blank page

**Solutions:**
1. Clear browser cache
2. Try incognito/private mode
3. Try different browser (Chrome recommended)
4. Check browser console for JavaScript errors (F12)

---

## Next Steps

✅ Application is running successfully!

**What you can do now:**
1. Test with different patient data
2. Read the [API Documentation](API_DOCUMENTATION.md)
3. Explore the code and make modifications
4. Deploy to production (see deployment guides)

---

## Getting Help

If you encounter issues:

1. **Check existing issues:** [GitHub Issues](https://github.com/Sayedani-29/heart-disease-analysis/issues)
2. **Read documentation:** README.md, API_DOCUMENTATION.md
3. **Create new issue:** Provide error messages and steps to reproduce

---

## Shutting Down

To stop the application:

1. **Stop Streamlit:** Press `Ctrl+C` in the Streamlit terminal
2. **Stop FastAPI:** Press `Ctrl+C` in the API terminal
3. **Deactivate environment:** Type `deactivate` and press Enter

---

**Happy predicting! 🎉**
