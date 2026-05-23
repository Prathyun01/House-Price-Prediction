from flask import Flask,render_template,request
import numpy as np
import joblib
app=Flask(__name__)
model=joblib.load('model.pkl')
scaler=joblib.load('scaler.pkl')
@app.route('/')
def home():
    return render_template('index.html')
@app.route('/predict',methods=['POST'])
def predict():
    area=float(request.form['area'])
    bedrooms=int(request.form['bedrooms'])
    bathrooms=int(request.form['bathrooms'])
    stories=int(request.form['stories'])
    mainroad=int(request.form['mainroad'])
    guestroom=int(request.form['guestroom'])
    basement=int(request.form['basement'])
    hotwaterheating=int(request.form['hotwaterheating'])
    airconditioning=int(request.form['airconditioning'])
    parking=int(request.form['parking'])
    prefarea=int(request.form['prefarea'])
    semi_furnished=int(request.form['semi_furnished'])
    unfurnished=int(request.form['unfurnished'])
    features=np.array([[
        area,
        bedrooms,
        bathrooms,
        stories,
        mainroad,
        guestroom,
        basement,
        hotwaterheating,airconditioning,
        parking,
        prefarea,
        semi_furnished,
        unfurnished
        ]])
    scaled_features=scaler.transform(features)
    prediction=np.exp(model.predict(scaled_features))
    return render_template(
        'index.html',
        prediction_text=f'Predicted Price:{prediction[0]}'
        )
if __name__=='__main__':
    app.run(debug=True)
