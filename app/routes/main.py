from flask import Blueprint, render_template, redirect, url_for, flash, abort, request
from flask_login import login_required, current_user
from app.forms.note_form import Create_Note
from app.models import Note
from sqlalchemy import select, update, delete
from app.extensions import db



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
    note = Note(
      title = form.title.data,
      content = form.content.data,
      user = current_user
    )

    db.session.add(note)
    db.session.commit()

    flash("Note created successfully", "success")
    return redirect(url_for("main.dashboard"))

  return render_template("create.html", form=form)


@main.route("/view_note", methods=["GET"])
@login_required
def view():
  search = request.args.get("q", "").strip()

  if search:
    like_term = f"%{search}%"
    my_notes = db.session.scalars(
      select(Note).where(Note.title.ilike(like_term), Note.user == current_user)
    ).all()

  else:
    my_notes = db.session.scalars(
      select(Note).where(Note.user == current_user)
    ).all()
    
  return render_template("view.html", notes=my_notes, search=search)


@main.route("/edit/<int:note_id>", methods=["GET", "POST"])
@login_required
def edit(note_id):
  note = db.session.scalar(
    select(Note).where(Note.id == note_id)
  )

  if not note:
    abort(404)

  if note.user != current_user:
    abort(403)

  form = Create_Note()

  if request.method == "GET":
    form.title.data = note.title
    form.content.data = note.content

  if form.validate_on_submit():
    note.title = form.title.data
    note.content = form.content.data
    db.session.commit()

    flash("Successfully edited a note", "success")
    return redirect(url_for("main.view"))

  return render_template("create.html", form=form)
  

@main.route("/delete/<int:note_id>", methods=["POST"])
@login_required
def delete(note_id):
  note = db.session.scalar(
    select(Note).where(Note.id == note_id)
  )

  if not note:
    abort(404)

  if note.user != current_user:
    abort(403)

  db.session.delete(note)
  db.session.commit()
  flash("Note deleted succesfully.", "success")
  return redirect(url_for("main.view"))


