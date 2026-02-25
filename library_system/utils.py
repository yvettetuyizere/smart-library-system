from datetime import datetime
from functools import wraps


# Logging decorator
def track_access(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{time}] {func.__name__} called")
        return func(*args, **kwargs)
    return wrapper


# Closure for permission control
def permission_check(required_role):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            role = kwargs.get("user_role")
            if role != required_role:
                raise PermissionError("Admin permission required")
            return func(*args, **kwargs)
        return wrapper
    return decorator