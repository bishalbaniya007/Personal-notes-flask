from flask import Blueprint, render_template
from flask_login import login_required
from app.forms.note_form import Create_Note

main = Blueprint("main", __name__)

@main.route("/")
def home():
  return render_template("home.html")

@main.route("/dashboard")
@login_required
def dashboard():
  return render_template("dashboard.html")


@main.route("/create_note", methods=["GET", "POST"])
@login_required
def create():
  form = Create_Note()

  if form.validate_on_submit():
    pass

  return render_template("create.html", form=form)