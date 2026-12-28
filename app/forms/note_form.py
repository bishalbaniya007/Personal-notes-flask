from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Email, EqualTo, ValidationError, Regexp, Length
from app.extensions import db
from app.models import User
from sqlalchemy import select

class Create_Note(FlaskForm):
  title = StringField(
    "Title",
    validators=[DataRequired(),
                Length(max=50)]
  )

  content = TextAreaField(
    "Content",
    validators=[DataRequired()]
  )

  submit = SubmitField("Save")