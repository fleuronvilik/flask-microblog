from flask import render_template
from app import app

@app.get("/")
def index():
    return render_template("index.html")

@app.get("/hello")
def hello():
    return "hello, flask"
