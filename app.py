from flask import Flask, request, redirect, render_template
from flask_pymongo import PyMongo

app = Flask(__name__)
app.config["MONGO_URI"] = "mongodb://localhost:27017/userDB"
mongo = PyMongo(app)

@app.route('/')
def index():
    return render_template('form.html')

@app.route('/submit', methods=['POST'])
def submit():
    user = {
        "username": request.form['username'],
        "dob": request.form['dob'],
        "phone": request.form['phone'],
        "aadhaar": request.form['aadhaar'],
        "address": request.form['address']
    }
    mongo.db.users.insert_one(user)
    return redirect('/success')

@app.route('/success')
def success():
    return "<h2>Form submitted successfully!</h2>"

if __name__ == '__main__':
    app.run(debug=True)
