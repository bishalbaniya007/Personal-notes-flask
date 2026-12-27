from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, ValidationError, Regexp, Length
from app.extensions import db
from app.models import User
from sqlalchemy import select

class RegisterForm(FlaskForm):
  email = StringField(
    "Email",
    validators=[
      DataRequired(),
      Email(),
      Length(max=50)
    ]
  )

  username = StringField(
    "Username",
    validators=[
      DataRequired(),
      Length(min=4, max=20)
    ]
  )

  password = PasswordField(
    "Password",
    validators=[
      DataRequired(),
      Length(min=4),
      Regexp(r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[^A-Za-z0-9]).{8,}$',
                       message="Password must contain  at least 1 lowercase, 1 uppercase, 1 number, and 1 special character.")
    ]
  )

  confirm_password = PasswordField(
    "Confirm Password",
    validators=[
      DataRequired(),
      EqualTo('password', message="Passwords do not match.")
    ]
  )

  submit = SubmitField("Register")

  # custom validators
  def validate_username(self, field):
    if db.session.scalar(select(User).where(User.username == field.data)):
      raise ValidationError("Username is already taken.")

  def validate_email(self, field):
    if db.session.scalar(select(User).where(User.email == field.data.lower())):
      raise ValidationError("Email is already taken.")


class LoginForm(FlaskForm):
  username = StringField(
    "Username",
    validators=[DataRequired()]
  )

  password = PasswordField(
    "Password",
    validators=[
      DataRequired()
    ]
  )

  submit = SubmitField("Login")


