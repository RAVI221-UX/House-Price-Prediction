from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

# Load CSV (must be inside quotes)
data = pd.read_csv("Cleaned_data.csv")

@app.route('/')
def index():
    locations = sorted(data['location'].unique())
    return render_template('index.html', locations=locations)

if __name__== "__main__":
    app.run(debug=True, port=5001)
