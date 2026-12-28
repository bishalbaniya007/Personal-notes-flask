from flask import Blueprint, render_template, redirect, url_for, flash
from app.forms.auth_form import RegisterForm, LoginForm
from app.models import User
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy import select
from app.extensions import db
from flask_login import login_user, logout_user, login_required

auth = Blueprint("auth", __name__)

@auth.route("/register", methods=["GET", "POST"])
def register():
  form = RegisterForm()
  
  if form.validate_on_submit():
    user = User(
      username = form.username.data,
      email = form.email.data.lower(),
      password_hash = generate_password_hash(form.password.data)
    )

    db.session.add(user)
    db.session.commit()
    flash("Account created successfully.", "success")

    return redirect(url_for("auth.login"))

  return render_template("register.html", form=form)

@auth.route("/login", methods=["GET", "POST"])
def login():
  form = LoginForm()

  if form.validate_on_submit():
    username = form.username.data
    password = form.password.data

    user = db.session.scalar(select(User).where(User.username == username))

    if user and check_password_hash(user.password_hash, password):
      login_user(user)
      flash("Logged in successfully.", "success")
      return redirect(url_for("main.dashboard"))

    flash("Invalid username or password.", "danger")

  return render_template("login.html", form=form)


@auth.route("/logout", methods=["POST"])
@login_required
def logout():
  logout_user()
  flash("You have been logged out.", "success")
  return redirect(url_for("main.home"))