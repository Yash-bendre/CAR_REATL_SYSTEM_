from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db=SQLAlchemy()

def create_app():
    app=Flask(__name__)
    
    app.config['SECRET_KEY']='MY_SECRETE_KEY'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///rental.db'
    
    db.init_app(app)
    
    from app.routes.auth import auth_bp
    from app.routes.car import car_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(car_bp)
    
    return app
    