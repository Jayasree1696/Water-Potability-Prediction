# Water Potability Prediction 

A machine learning-based application that predicts whether water is likely to be potable (safe for drinking) based on its water-quality measurements.

The project combines an **XGBoost machine learning model**, **FastAPI backend**, **Streamlit frontend**, and **SQLite database** to provide predictions and maintain a history of water-quality checks.

## Project Overview

Access to safe drinking water is essential for public health. This project explores how machine learning can help assess water potability using measurable water-quality parameters.

Users can enter water-quality values through a Streamlit interface. The application sends these values to a FastAPI backend, which uses a trained XGBoost model to estimate the probability that the water is potable.

The prediction and input measurements are stored in an SQLite database for future reference.

## Features

- Predicts water potability using a trained XGBoost classifier.
- Accepts nine water-quality measurements.
- Provides a probability score along with the prediction.
- Uses FastAPI to serve machine learning predictions.
- Uses Pydantic for request validation.
- Stores prediction results in an SQLite database.
- Maintains a history of previous water-quality checks.
- Provides an interactive Streamlit user interface.
- Includes automatic API documentation through Swagger UI.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Preparing input data |
| XGBoost | Machine learning classification |
| Joblib | Loading the trained model |
| FastAPI | Backend API |
| Pydantic | Input and response validation |
| SQLAlchemy | Database ORM |
| SQLite | Storing prediction history |
| Streamlit | Frontend interface |
| Uvicorn | Running the FastAPI server |

## Water Quality Parameters

The application uses the following nine features:

| Parameter | Description |
|---|---|
| pH | Indicates the acidity or alkalinity of water |
| Hardness | Measures the concentration of calcium and magnesium salts |
| Solids | Total dissolved solids in water |
| Chloramines | Measures chloramine concentration |
| Sulfate | Measures sulfate concentration |
| Conductivity | Measures the ability of water to conduct electricity |
| Organic Carbon | Measures organic carbon content |
| Trihalomethanes | Measures trihalomethane concentration |
| Turbidity | Measures the cloudiness of water |

**Target variable:**
- `1` – Potable water
- `0` – Non-potable water

## System Architecture

The application follows this workflow:

1. The user enters water-quality measurements through Streamlit.
2. Streamlit sends the input data to the FastAPI backend.
3. Pydantic validates the incoming data.
4. The XGBoost model predicts water potability.
5. The prediction and probability are stored in the SQLite database.
6. The result is displayed to the user through Streamlit.

```mermaid
flowchart TD
    A[User] --> B[Streamlit Frontend]
    B --> C[FastAPI Backend]
    C --> D[Pydantic Validation]
    D --> E[XGBoost Model]
    E --> F[Prediction and Probability]
    F --> G[SQLite Database]
    F --> B
    G --> H[Prediction History]
    H --> B
```

## Project Structure

```text
Water-Potability-Prediction/
│
├── app.py
├── main.py
├── model.py
├── schemas.py
├── database.py
├── water quality alert.py
├── water_potability.csv
├── requirements.txt
├── .gitignore
│
├── models/
│   ├── xgb_model.pkl
│   ├── imputer.pkl
│   └── water_quality_model.pkl
│
└── README.md
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/predict` | Predicts water potability |
| GET | `/history` | Retrieves previous prediction records |

API documentation is available through Swagger UI at:

`http://127.0.0.1:8000/docs`

## Application Screenshots

### 1. Water Quality Input Page

![Water Quality Input](screenshots/prediction_page.png)

### 2. Prediction Result

![Prediction Result](screenshots/prediction_result.png)

### 3. Prediction History

![Prediction History](screenshots/prediction_history.png)
## How to Run

**Start the FastAPI backend:**

```bash
python -m uvicorn main:app --reload
```

**Start the Streamlit frontend in another terminal:**

```bash
python -m streamlit run app.py
```

## Note

This application provides machine learning-based predictions. Its results should not be treated as a substitute for laboratory water-quality testing or official drinking-water safety assessments.

## Author

**Jayasree**

GitHub: [Jayasree1696](https://github.com/Jayasree1696)

Project Repository: [Water Potability Prediction](https://github.com/Jayasree1696/Water-Potability-Prediction)

