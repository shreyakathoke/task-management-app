from extensions import db

# -----------------------------
# USER MODEL
# -----------------------------
class User(db.Model):
    __tablename__ = "user"  # explicitly define table name

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="user")

    tasks = db.relationship("Task", backref="user", lazy=True)

    def __repr__(self):
        return f"<User {self.email}>"


# -----------------------------
# TASK MODEL
# -----------------------------
class Task(db.Model):
    __tablename__ = "task"  # explicitly define table name

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)

    def __repr__(self):
        return f"<Task {self.title}>"
