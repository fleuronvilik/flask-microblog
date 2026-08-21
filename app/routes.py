from flask import render_template, flash, redirect, url_for
from app import app
from app.forms import LoginForm

@app.route("/")
def index():
    user_john = { "username": "John" }
    posts = [
        {
            "author": { "username": "Paul" },
            "body": "Pray without ceasing"
        },
        {
            "author": { "username": "Peter" },
            "body": "Rise up and walk"
        },
        {
            "author": { "username": "Mary" },
            "body": "Be it unto me according to thy word"
        }
    ]
    return render_template("index.html", title="Home", posts=posts, user=user_john)


@app.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        flash(f"Login requested for {form.username.data}, remember_me={form.remember_me.data}")
        return redirect(url_for("index"))
    return render_template("login.html", form=form)


@app.get("/hello")
def hello():
    return "hello, flask"
