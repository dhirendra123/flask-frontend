from flask import Flask, render_template, request
import requests

app = Flask(__name__)

BACKEND_URL = "http://backend:5000/api/users"  # Docker service name

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        user_data = {
            "name": request.form.get('name'),
            "age": request.form.get('age'),
            "city": request.form.get('city'),
            "state": request.form.get('state'),
            "profession": request.form.get('profession'),
            "salary": request.form.get('salary')
        }
        try:
            requests.post(BACKEND_URL, json=user_data)
        except Exception as e:
            return f"Error sending data to backend: {e}"
        return render_template('result.html', user=user_data)
    return render_template('index.html')
    
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

