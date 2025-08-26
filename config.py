from datetime import timedelta

class Config:
     SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:@localhost/hun_db'
     JWT_SECRET_KEY = "portfolio" 
     JWT_EXPIRATION_DELTA = timedelta(minutes=10)
