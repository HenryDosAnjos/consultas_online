from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/template/login_cadastro.html')
def home():
    return render_template('login_cadastro.html')


if __name__ == '__main__':  
    app.run(debug=True)