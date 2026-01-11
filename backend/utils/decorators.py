from flask_jwt_extended import get_jwt_identity
from functools import wraps
from models import User

def role_required(role):
    def wrapper(fn):
        @wraps(fn)
        def decorator(*args, **kwargs):
            user = User.query.get(get_jwt_identity())
            if user.role != role:
                return {"message": "Access denied"}, 403
            return fn(*args, **kwargs)
        return decorator
    return wrapper
