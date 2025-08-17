from flask import Flask,render_template,request
import pickle 
import numpy as np

app=Flask(__name__)

# Loading the model
model=pickle.load(open('model.pkl','rb'))

@app.route('/')
def home():
    return render_template('1.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        cgpa = float(request.form['cgpa'])
        iq = float(request.form['iq'])
        final_features = [[cgpa, iq]]
        prediction = model.predict(final_features)
        return render_template('result.html', prediction=prediction)
    except Exception as e:
        return f"Error: {e}"

if __name__=='__main__':
    app.run(debug=True)