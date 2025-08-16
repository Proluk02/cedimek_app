from functools import wraps
from flask import abort
from flask_login import current_user


def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or 'Admin' not in [role.name for role in current_user.roles]:
            abort(403)  # Erreur "Forbidden"
        return f(*args, **kwargs)

    return decorated_function
