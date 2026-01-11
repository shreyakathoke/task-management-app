class Config:
    SECRET_KEY = "secret123"
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:amol**2301@localhost/taskdb"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = "jwt-secret"
