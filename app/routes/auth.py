from flask import Blueprint, render_template
from app.forms.auth_form import RegisterForm, LoginForm

auth = Blueprint("auth", __name__)

@auth.route("/")
def home():
  return render_template("home.html")

@auth.route("/register", methods=["GET", "POST"])
def register():
  form = RegisterForm()
  
  if form.validate_on_submit():
    pass

  return render_template("register.html", form=form)

@auth.route("/login")
def login():
  return render_template("login.html")