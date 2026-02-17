# API Documentation

## Heart Disease Prediction API

This document describes the FastAPI backend for the Heart Disease Prediction System.

## Base URL

```
http://127.0.0.1:8000
```

## Endpoints

### 1. Health Check

**GET** `/`

Check if the API is running.

**Response:**
```json
{
  "message": "Heart Disease Prediction API is running"
}
```

---

### 2. Predict Heart Disease

**POST** `/predict`

Predict heart disease risk based on clinical parameters.

#### Request Headers
```
Content-Type: application/json
```

#### Request Body

| Field | Type | Description | Range/Values |
|-------|------|-------------|--------------|
| age | integer | Patient's age in years | 1-120 |
| sex | integer | Biological sex | 0 (Female), 1 (Male) |
| chest_pain_type | integer | Type of chest pain | 0-3 |
| resting_blood_pressure | integer | Resting blood pressure (mm Hg) | 80-220 |
| cholesterol | integer | Serum cholesterol (mg/dl) | 100-600 |
| fasting_blood_sugar | integer | Fasting blood sugar > 120 mg/dl | 0 (No), 1 (Yes) |
| resting_ecg | integer | Resting ECG results | 0-2 |
| max_heart_rate | integer | Maximum heart rate achieved | 60-220 |
| exercise_induced_angina | integer | Exercise induced angina | 0 (No), 1 (Yes) |
| st_depression | float | ST depression induced by exercise | 0.0-10.0 |
| st_slope | integer | Slope of peak exercise ST segment | 0-2 |
| num_major_vessels | integer | Number of major vessels | 0-3 |
| thalassemia | integer | Thalassemia test result | 0-3 |

#### Detailed Field Descriptions

**chest_pain_type:**
- 0: Typical Angina
- 1: Atypical Angina
- 2: Non-Anginal Pain
- 3: Asymptomatic

**resting_ecg:**
- 0: Normal
- 1: ST-T Wave Abnormality
- 2: Left Ventricular Hypertrophy

**st_slope:**
- 0: Upsloping
- 1: Flat
- 2: Downsloping

**thalassemia:**
- 0: Normal
- 1: Fixed Defect
- 2: Reversible Defect
- 3: Not Described

#### Example Request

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

#### Example Response (Success)

**Status Code:** 200 OK

```json
{
  "prediction": "No Heart Disease"
}
```

or

```json
{
  "prediction": "Heart Disease Detected"
}
```

#### Example Response (Error)

**Status Code:** 422 Unprocessable Entity

```json
{
  "detail": [
    {
      "loc": ["body", "age"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

**Status Code:** 500 Internal Server Error

```json
{
  "detail": "Internal server error"
}
```

---

## Testing the API

### Using cURL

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

### Using Python requests

```python
import requests

url = "http://127.0.0.1:8000/predict"

data = {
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

response = requests.post(url, json=data)
print(response.json())
```

### Using Postman

1. Set method to **POST**
2. Enter URL: `http://127.0.0.1:8000/predict`
3. Go to **Body** tab
4. Select **raw** and **JSON**
5. Paste the example request JSON
6. Click **Send**

---

## Interactive API Documentation

FastAPI automatically generates interactive API documentation.

### Swagger UI
Visit: `http://127.0.0.1:8000/docs`

### ReDoc
Visit: `http://127.0.0.1:8000/redoc`

---

## Error Handling

The API implements proper error handling:

- **400 Bad Request**: Invalid input data
- **422 Unprocessable Entity**: Validation errors
- **500 Internal Server Error**: Server-side errors

All errors return a JSON response with a `detail` field explaining the error.

---

## Rate Limiting

Currently, there is no rate limiting implemented. For production use, consider implementing rate limiting using libraries like `slowapi`.

---

## CORS

The API includes CORS middleware to allow requests from the Streamlit frontend. Adjust the `allow_origins` list in the FastAPI app for production use.

---

## Security Considerations

- Input validation is performed on all endpoints
- For production deployment:
  - Use HTTPS
  - Implement authentication
  - Add rate limiting
  - Set appropriate CORS policies
  - Use environment variables for configuration

---

## Model Information

The prediction model is loaded from `best_heart_disease_model.pkl`. Ensure this file is present in the same directory as the API server.

**Model Type:** Scikit-learn compatible model (e.g., Random Forest, Logistic Regression, etc.)

**Input Features:** 13 clinical parameters
**Output:** Binary classification (Heart Disease / No Heart Disease)

---

## Support

For issues or questions, please:
- Open an issue on GitHub
- Check the main README.md for general information
- Review the CONTRIBUTING.md for contribution guidelines
