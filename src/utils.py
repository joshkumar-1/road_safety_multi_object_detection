import time
def fps_decorator(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        res = func(*args, **kwargs)
        end = time.time()
        fps = 1.0 / (end - start) if end > start else 0.0
        return res, fps
    return wrapper
