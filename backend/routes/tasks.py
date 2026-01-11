# routes/tasks.py
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from extensions import db
from models import Task, User

# Create blueprint for tasks
task_bp = Blueprint("tasks", __name__, url_prefix="/api/v1/tasks")


# ----------------------------
# GET all tasks (admin sees all, user sees own)
# ----------------------------
@task_bp.route("", methods=["GET"])
@jwt_required()
def get_tasks():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)

    if not user:
        return jsonify({"message": "User not found"}), 404

    if user.role == "admin":
        tasks = Task.query.all()
    else:
        tasks = Task.query.filter_by(user_id=user.id)

    tasks_list = [{"id": t.id, "title": t.title, "user_id": t.user_id} for t in tasks]
    return jsonify(tasks_list), 200


# ----------------------------
# POST - Create a new task
# ----------------------------
@task_bp.route("", methods=["POST"])
@jwt_required()
def create_task():
    data = request.get_json()

    if not data or "title" not in data:
        return jsonify({"message": "Title required"}), 400

    user_id = get_jwt_identity()
    task = Task(title=data["title"], user_id=user_id)

    try:
        db.session.add(task)
        db.session.commit()
        return jsonify({"id": task.id, "title": task.title, "user_id": task.user_id}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": f"Failed to create task: {str(e)}"}), 500


# ----------------------------
# DELETE - Delete a task by ID
# ----------------------------
@task_bp.route("/<int:id>", methods=["DELETE"])
@jwt_required()
def delete_task(id):
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    task = Task.query.get_or_404(id)

    # Only admin or task owner can delete
    if user.role != "admin" and task.user_id != user.id:
        return jsonify({"message": "Access denied"}), 403

    try:
        db.session.delete(task)
        db.session.commit()
        return jsonify({"message": "Task deleted successfully"}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": f"Failed to delete task: {str(e)}"}), 500


# ----------------------------
# PATCH - Update task title
# ----------------------------
@task_bp.route("/<int:id>", methods=["PATCH"])
@jwt_required()
def update_task(id):
    data = request.get_json()

    if not data or "title" not in data:
        return jsonify({"message": "Title required"}), 400

    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    task = Task.query.get_or_404(id)

    # Only admin or task owner can update
    if user.role != "admin" and task.user_id != user.id:
        return jsonify({"message": "Access denied"}), 403

    try:
        task.title = data["title"]
        db.session.commit()
        return jsonify({"id": task.id, "title": task.title, "user_id": task.user_id}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": f"Failed to update task: {str(e)}"}), 500
