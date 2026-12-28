from flask import Flask
from config import Config
from app.extensions import db, login_manager, migrate, csrf

def create_app(config_class = Config):
  app = Flask(__name__)
  app.config.from_object(config_class)

  db.init_app(app)
  from app import models
  migrate.init_app(app, db)
  login_manager.init_app(app)
  login_manager.login_view = "auth.login" # This redirects unauthenticated visitors to your login page.
  csrf.init_app(app)


  from app.routes.main import main
  from app.routes.auth import auth
  app.register_blueprint(main)
  app.register_blueprint(auth)

  return app