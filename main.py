import pandas as pd
from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load cleaned dataset
data = pd.read_csv("Cleaned_data.csv")
pipe = pickle.load(open("Ridge_model.pkl", "rb"))



@app.route('/')
def index():
    locations = sorted(data['location'].unique())
    return render_template('index.html', locations=locations)

@app.route('/predict' , methods=['POST'])
def predict():
    location = request.form('location')
    bhk = request.form('bhk')
    bath = request.form('bath')
    sqft = request.form('total_sqft')

    print(location, bhk, bath, sqft)

    # Prepare input for model
    input = pd.DataFrame([[location,sqft,bath,bhk]], columns=['location','bhk','bath','total_sqft'])
    prediction = pipe.predict(input)[0] * 1e5


    return str(np.round(prediction,2)

if __name__ == "__main__":
    app.run(debug=True, port=5001)
