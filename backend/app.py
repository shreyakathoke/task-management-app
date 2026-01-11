from flask import Flask
from config import Config
from extensions import db, jwt, bcrypt
from routes.auth import auth_bp
from routes.tasks import task_bp
from flask_cors import CORS

app = Flask(__name__)
app.config.from_object(Config)

# Initialize extensions
db.init_app(app)
jwt.init_app(app)
bcrypt.init_app(app)
CORS(app)  # important for frontend React

# Register blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(task_bp)

# Create tables
with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return {"message": "Task Management API is running"}

if __name__ == "__main__":
    app.run(debug=True)
