import tornado.web
import tornado.ioloop
import json
from typing import Union, Dict

try:
    from .functional import calculate
except ImportError:
    from functional import calculate


class Calculator(tornado.web.RequestHandler):
    def get(self) -> None:
        # Если параметры переданы - вычисляем результат
        if all(self.get_argument(name, None) for name in ['a', 'b', 'operation']):
            try:
                a: float = float(self.get_argument('a'))
                b: float = float(self.get_argument('b'))
                operation: str = self.get_argument('operation')

                result: Union[Dict[str, float], Dict[str, str]] = calculate(a, b, operation)

                # Отправляем HTML страницу с результатом
                self.write(self.get_html(a, b, operation, result))

            except ValueError:
                self.set_status(400)
                self.write(self.get_html(None, None, None, {"error": "Неверные аргументы"}))
        else:
            # Если параметров нет - показываем пустую форму
            self.write(self.get_html(None, None, None, None))

    def get_html(self, a, b, operation, result):
        html = """
        <!DOCTYPE html>
        <html lang="ru">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Калькулятор</title>
            <style>
                body {
                    font-family: Arial, sans-serif;
                    max-width: 500px;
                    margin: 50px auto;
                    padding: 20px;
                    background-color: #f5f5f5;
                }
                .calculator {
                    background: white;
                    padding: 30px;
                    border-radius: 10px;
                    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
                }
                h1 {
                    text-align: center;
                    color: #333;
                }
                .form-group {
                    margin-bottom: 15px;
                }
                label {
                    display: block;
                    margin-bottom: 5px;
                    font-weight: bold;
                }
                input, select {
                    width: 100%;
                    padding: 10px;
                    border: 1px solid #ddd;
                    border-radius: 5px;
                    font-size: 16px;
                }
                button {
                    width: 100%;
                    padding: 12px;
                    background: #007bff;
                    color: white;
                    border: none;
                    border-radius: 5px;
                    font-size: 16px;
                    cursor: pointer;
                }
                button:hover {
                    background: #0056b3;
                }
                .result {
                    margin-top: 20px;
                    padding: 15px;
                    border-radius: 5px;
                    text-align: center;
                    font-size: 18px;
                }
                .success {
                    background: #d4edda;
                    color: #155724;
                    border: 1px solid #c3e6cb;
                }
                .error {
                    background: #f8d7da;
                    color: #721c24;
                    border: 1px solid #f5c6cb;
                }
            </style>
        </head>
        <body>
            <div class="calculator">
                <h1>🧮 Калькулятор</h1>

                <form method="GET" action="/">
                    <div class="form-group">
                        <label for="a">Число A:</label>
                        <input type="number" id="a" name="a" step="any" 
                               value="""" + (str(a) if a is not None else "") + """"
                               placeholder="Введите первое число" required>
                    </div>

                    <div class="form-group">
                        <label for="b">Число B:</label>
                        <input type="number" id="b" name="b" step="any"
                               value="""" + (str(b) if b is not None else "") + """"
                               placeholder="Введите второе число" required>
                    </div>

                    <div class="form-group">
                        <label for="operation">Операция:</label>
                        <select id="operation" name="operation" required>
                            <option value="">Выберите операцию</option>
                            <option value="add" """ + ("selected" if operation == 'add' else "") + """>Сложение (+)</option>
                            <option value="subtract" """ + ("selected" if operation == 'subtract' else "") + """>Вычитание (-)</option>
                            <option value="multiply" """ + ("selected" if operation == 'multiply' else "") + """>Умножение (×)</option>
                            <option value="divide" """ + ("selected" if operation == 'divide' else "") + """>Деление (÷)</option>
                        </select>
                    </div>

                    <button type="submit">Вычислить</button>
                </form>
        """

        if result is not None:
            if 'error' in result:
                html += """
                <div class="result error">
                    ❌ Ошибка: """ + result['error'] + """
                </div>
                """
            else:
                html += """
                <div class="result success">
                    ✅ Результат: """ + str(result['result']) + """
                </div>
                """

        html += """
            </div>
        </body>
        </html>
        """
        return html


def make_app() -> tornado.web.Application:
    return tornado.web.Application([
        (r"/", Calculator),
    ])


if __name__ == "__main__":
    app = make_app()
    app.listen(8888)
    print("Сервер запущен на http://localhost:8888")
    tornado.ioloop.IOLoop.current().start()