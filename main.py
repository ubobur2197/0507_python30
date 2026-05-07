def log_function_call(func):
    def wrapper(*args, **kwargs):
        print(f"Funksiya nomi: {func.__name__}")
        print(f"Argumentlar: {args}, {kwargs}")
        result = func(*args, **kwargs)
        print(f"Natija: {result}")
        return result
    return wrapper

@log_function_call
def qoshish(a, b):
    return a + b

@log_function_call
def ayirish(a, b):
    return a - b

@log_function_call
def kopaytirish(a, b):
    return a * b

@log_function_call
def boish(a, b):
    if b == 0:
        raise ZeroDivisionError("Bo'lish uchun ikkinchi argument 0 bo'lishi mumkin emas")
    return a / b

def asosiy():
    qoshish(5, 7)
    ayirish(10, 3)
    kopaytirish(4, 9)
    try:
        boish(12, 0)
    except ZeroDivisionError as e:
        print(e)

asosiy()