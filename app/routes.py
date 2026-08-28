from flask import render_template, flash, redirect, url_for
from flask_login import current_user, login_user, logout_user
from app import app, db
from app.models import User
from app.forms import LoginForm

import sqlalchemy as sa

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
    if current_user.is_authenticated:
        return redirect(url_for("index"))
    form = LoginForm()
    if form.validate_on_submit():
        user = db.session.scalar(sa.select(User).where(User.username == form.username.data))
        if user is None or not user.check_password(form.password.data):
            flash("Invalid username or password")
            return redirect(url_for("login"))
        login_user(user, remember=form.remember_me.data)
        return redirect(url_for("index"))
    return render_template("login.html", form=form)

@app.route("/logout")
def logout():
    logout_user()
    return redirect(url_for("login"))

@app.get("/hello")
def hello():
    return "hello, flask"
