# FastAPI Insurance Premium & Patient API

This repository contains two FastAPI applications and a Streamlit frontend:

- `Patients.py` - Patient management API with CRUD support and BMI-based verdicts.
- `app.py` - Insurance premium category prediction API using a saved ML model.
- `frontend.py` - Streamlit interface for entering user details and calling the prediction API.

## Files

- `app.py` - FastAPI prediction endpoint at `/predict`.
- `Patients.py` - FastAPI patient CRUD API with routes for viewing, sorting, creating, updating, and deleting patients.
- `frontend.py` - Streamlit UI for the prediction API.
- `requirements.txt` - Python dependencies.
- `patients.json` - Sample patient data storage used by `Patients.py`.
- `insurance_model.pkl` - Saved machine learning model file.

## Prerequisites

- Python 3.11+ recommended
- Windows PowerShell or terminal
- Virtual environment (recommended)

## Install

```bash
cd e:\FastApI
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

## Run the prediction API

The prediction backend is defined in `app.py`.

```bash
cd e:\FastApI
.\venv\Scripts\python.exe -m uvicorn app:app --reload
```

By default, this starts the API on `http://127.0.0.1:8000`.

## Run the Streamlit frontend

Start the Streamlit UI from `frontend.py`:

```bash
cd e:\FastApI
.\venv\Scripts\python.exe -m streamlit run frontend.py
```

Open the displayed URL in a browser, typically `http://localhost:8501`.

## Run the patient API

To run the patient management API from `Patients.py`:

```bash
cd e:\FastApI
.\venv\Scripts\python.exe -m uvicorn Patients:app --reload
```

## API Endpoints

### Prediction API (`app.py`)

- `POST /predict`
  - Accepts JSON with:
    - `age` (int)
    - `weight` (float)
    - `height` (float)
    - `income_lpa` (float)
    - `smoker` (bool)
    - `city` (string)
    - `occupation` (one of `retired`, `freelancer`, `student`, `government_job`, `business_owner`, `unemployed`, `private_job`)
  - Returns:
    - `predicted_category`

### Patient API (`Patients.py`)

- `GET /` - Basic welcome message.
- `GET /about` - Project description.
- `GET /view` - Returns all patient records from `patients.json`.
- `GET /patient/{patient_id}` - Returns a patient by ID.
- `GET /sort?sort_by=<field>&order=<asc|desc>` - Sort patients by `height`, `weight`, or `bmi`.
- `POST /create` - Create a new patient record.
- `PUT /edit/{patient_id}` - Update an existing patient.
- `DELETE /delete/{patient_id}` - Delete a patient.

## Patient model details

`Patients.py` validates patient data with Pydantic and computes:

- `bmi` from height and weight
- `verdict` category:
  - `Underweight`
  - `Normal`
  - `Overweight`
  - `Obese`

## Important notes

- `app.py` expects a file named `model.pkl` in the project root.
- The repository currently contains `insurance_model.pkl`; rename or update `app.py` before running the prediction backend.
- `frontend.py` is configured to call `http://127.0.0.1:8000/predict`.
- `frontend.py` currently expects the prediction response to include a nested `response` object with `predicted_category`, `confidence`, and `class_probabilities`. The current `app.py` response only returns `predicted_category`.

## Dependencies

The project depends on:

- `fastapi`
- `uvicorn`
- `scikit-learn`
- `streamlit`
- `pandas`

Install all dependencies with:

```bash
pip install -r requirements.txt
```

## Suggested fixes

If you want the frontend and backend to work together:

1. Rename `insurance_model.pkl` to `model.pkl` or update `app.py` to load the correct model filename.
2. Update `app.py` to return the same response structure expected by `frontend.py`, or adjust `frontend.py` to parse the current backend response.
