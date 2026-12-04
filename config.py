import os
from dotenv import load_dotenv
from datetime import timedelta
load_dotenv()
class Config:
    SECRET_KEY = os.environ["SECRET_KEY"]                      
    SQLALCHEMY_DATABASE_URI = os.environ["DATABASE_URL"]
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SESSION_COOKIE_HTTPONLY = True      
    SESSION_COOKIE_SAMESITE = "Lax"     
    
    SESSION_COOKIE_SECURE = (
        os.environ.get("SESSION_COOKIE_SECURE", "false").lower() == "true"
    )

    PERMANENT_SESSION_LIFETIME = timedelta(minutes=30)
