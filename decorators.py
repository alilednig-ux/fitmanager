
from functools import wraps
from storage import log_system_action

def require_role(allowed_roles):
    """Decorator to restrict access based on user role"""
    def decorator(func):
        @wraps(func)
        def wrapper(user, *args, **kwargs):
            if isinstance(allowed_roles, str):
                roles = [allowed_roles]
            else:
                roles = allowed_roles
            
            if user.role not in roles:
                log_system_action(f"ACCESS DENIED: {user.username} tried to access {func.__name__}")
                raise PermissionError(f"Access denied. Required role: {', '.join(roles)}")
            return func(user, *args, **kwargs)
        return wrapper
    return decorator

def log_action(action_name=None):
    """Decorator to log function execution"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            name = action_name or func.__name__
            log_system_action(f"Action executed: {name}")
            try:
                result = func(*args, **kwargs)
                log_system_action(f"Action completed: {name}")
                return result
            except Exception as e:
                log_system_action(f"Action failed: {name} - {str(e)}")
                raise
        return wrapper
    return decorator
