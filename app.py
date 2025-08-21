from flask import Flask, render_template, request

app = Flask(__name__)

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
        return render_template('result.html', user=user_data)
    return render_template('index.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

