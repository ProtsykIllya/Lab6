from functools import wraps


def replace_a_with_o(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        if isinstance(result, str):
            return result.replace("а", "о").replace("А", "О")
        return result

    return wrapper