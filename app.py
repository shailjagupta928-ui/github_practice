#This code is from https://github.com/shailjagupta928-ui/github_practice/edit/main/app.py
#Flask app

from flask import Flask, render_template
app = Flask(__name__)


@app.route('/')
def hello_world():
    return render_template('index.html')


@app.route('/health')
def health():
    return 'Server is up and running'
