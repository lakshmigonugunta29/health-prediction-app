from flask import Flask,render_template,request,redirect
from flask_sqlalchemy import SQLAlchemy
from openai import OpenAI
import os

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///patients.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

from sklearn.tree import DecisionTreeClassifier

X = [
    [90,14,180],
    [95,15,170],
    [160,12,250],
    [170,11,260],
    [130,10,190],
    [125,9,185]
]

y = [
    "Healthy",
    "Healthy",
    "Diabetes Risk",
    "Diabetes Risk",
    "Anemia Risk",
    "Anemia Risk"
]

model = DecisionTreeClassifier()
model.fit(X, y)

def get_prediction(glucose, haemoglobin, cholesterol):
    result = model.predict([[glucose, haemoglobin, cholesterol]])
    return result[0]

class Patient(db.Model):

    id = db.Column(db.Integer,primary_key=True)

    fullname = db.Column(db.String(100))
    dob = db.Column(db.String(50))
    email = db.Column(db.String(100))

    glucose = db.Column(db.Float)
    haemoglobin = db.Column(db.Float)
    cholesterol = db.Column(db.Float)

    remarks = db.Column(db.Text)

with app.app_context():
    db.create_all()

def get_prediction(glucose, haemoglobin, cholesterol):

    result = model.predict(
        [[glucose, haemoglobin, cholesterol]]
    )

    return result[0]

@app.route('/')

def index():

    patients = Patient.query.all()

    return render_template(
        'index.html',
        patients=patients
    )

@app.route('/add',methods=['GET','POST'])

def add():

    if request.method=='POST':

        fullname=request.form['fullname']
        dob=request.form['dob']
        email=request.form['email']

        glucose=float(request.form['glucose'])
        haemoglobin=float(request.form['haemoglobin'])
        cholesterol=float(request.form['cholesterol'])

        remarks=get_prediction(
            glucose,
            haemoglobin,
            cholesterol
        )

        patient=Patient(
            fullname=fullname,
            dob=dob,
            email=email,
            glucose=glucose,
            haemoglobin=haemoglobin,
            cholesterol=cholesterol,
            remarks=remarks
        )

        db.session.add(patient)
        db.session.commit()

        return redirect('/')

    return render_template('add.html')

@app.route('/edit/<int:id>',methods=['GET','POST'])

def edit(id):

    patient=Patient.query.get(id)

    if request.method=='POST':

        patient.fullname=request.form['fullname']
        patient.dob=request.form['dob']
        patient.email=request.form['email']

        patient.glucose=float(
            request.form['glucose']
        )

        patient.haemoglobin=float(
            request.form['haemoglobin']
        )

        patient.cholesterol=float(
            request.form['cholesterol']
        )

        patient.remarks=get_prediction(
            patient.glucose,
            patient.haemoglobin,
            patient.cholesterol
        )

        db.session.commit()

        return redirect('/')

    return render_template(
        'edit.html',
        patient=patient
    )

@app.route('/delete/<int:id>')

def delete(id):

    patient=Patient.query.get(id)

    db.session.delete(patient)

    db.session.commit()

    return redirect('/')

if __name__=="__main__":
    app.run(debug=True)