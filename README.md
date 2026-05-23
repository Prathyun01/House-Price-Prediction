# House Price Prediction

End-to-end Machine Learning project for predicting house prices using Regression models with Flask web application deployment.

---

## Project Overview

This project predicts house prices based on different housing features such as:

- Area
- Bedrooms
- Bathrooms
- Stories
- Parking
- Air Conditioning
- Furnishing Status
- Main Road Access
- Basement Availability
- Preferred Area

The project includes:
- Data preprocessing
- Feature scaling
- Model training
- Flask web application
- Deployment-ready files

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Flask
- Joblib

---

## Project Structure

```bash
House-Price-Prediction/
│
├── house_price.ipynb
├── Housing.csv
├── main.py
├── model.pkl
├── scaler.pkl
├── requirements.txt
├── Procfile
├── runtime.txt
├── app.yaml
├── templates/
│   └── index.html
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/Prathyun01/House-Price-Prediction.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Flask app:

```bash
python main.py
```

---

## Output

The web application predicts house prices based on user input features.

---

## Future Improvements

- Deploy using Render/Heroku/GCP
- Add advanced regression models
- Improve UI design
- Add data visualizations

---

## Author

Prathyun Kumar