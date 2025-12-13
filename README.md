# Market-Price-Predictor
# AI Market Price Predictor

An end-to-end machine learning system that predicts commodity prices in Nigerian markets.  
The project includes data cleaning, model training, and a web interface for predictions.

---

## Features

- Data cleaning and preprocessing  
- Machine learning model using CatBoost  
- FastAPI backend for API requests  
- Streamlit web app interface  

---

## Project Structure

project-name/
├── data_cleaning/
│ ├── raw_data.rar # Zipped CSV files (extract before use)
│ └── cleaning_scripts.py
├── ml_model/
│ ├── train_model.py
│ ├── model.pkl
├── website/
│ ├── static/
│ ├── templates/
│ ├── routes/
│ └── app.py
├── requirements.txt
└── README.md


---

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/TechEng09/Market Price Prediction.git
cd Market Price Prediction
2. Extract zipped data files

Navigate to data_cleaning/ folder

Extract raw_data.rar to get the CSV files

Ensure the CSV files are in the expected location before running cleaning or training scripts

3. Install dependencies
pip install -r requirements.txt

4. Run backend API (FastAPI)
uvicorn main:app --reload

5.Run the Streamlit web app
streamlit run website/app.py
Notes

The data files are compressed to reduce repo size. Please extract them before use.

If you encounter missing file errors, verify you have extracted all CSV files correctly.

