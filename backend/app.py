from flask import Flask, request, jsonify, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# MySQL database connection
app.config ['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:rootpassword@db/usersdb'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    age = db.Column(db.Integer)
    city = db.Column(db.String(50))
    state = db.Column(db.String(50))
    profession = db.Column(db.String(100))
    salary = db.Column(db.Float)

# API endpoint to receive data from frontend
@app.route('/api/users', methods=['POST'])
def create_user():
    user = User(
        name=request.form.get('name'),
        age=request.form.get('age'),
        city=request.form.get('city'),
        state=request.form.get('state'),
        profession=request.form.get('profession'),
        salary=request.form.get('salary')
    )
    db.session.add(user)
    db.session.commit()
    return render_template('result.html', user=user)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

