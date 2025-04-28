from typing import Dict, Union

def calculate(a: float, b: float, operation: str) -> Union[Dict[str, float], Dict[str, str]]:
    """
    Выполняет арифметическую операцию над числами a и b.
    Возвращает словарь с результатом или ошибкой.
    """
    result: float  # Объявляем переменную один раз
    if operation == 'add':
        result = a + b
    elif operation == 'subtract':
        result = a - b
    elif operation == 'multiply':
        result = a * b
    elif operation == 'divide':
        if b == 0:
            return {"error": "Деление на 0"}
        result = a / b
    else:
        return {"error": "Неверная операция"}

    return {"result": result}