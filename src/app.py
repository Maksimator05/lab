import tornado.web
import json
from typing import Union, Dict
from src.functional import calculate  # Предполагается, что calculate аннотирована
#может что то тттт

class Calculator(tornado.web.RequestHandler):
    def get(self) -> None:
        try:
            # Получаем аргументы из запроса с явными типами
            a: float = float(self.get_argument('a'))
            b: float = float(self.get_argument('b'))
            operation: str = self.get_argument('operation')

            # Выполняем вычисление
            result: Union[Dict[str, float], Dict[str, str]] = calculate(a, b, operation)

            # Если в результате есть ошибка, возвращаем её с кодом 400
            if "error" in result:
                self.set_status(400)
                self.write(json.dumps(result))
            else:
                self.write(json.dumps(result))

        except ValueError:
            self.set_status(400)
            self.write(json.dumps({"error": "Неверные аргументы"}))


def make_app() -> tornado.web.Application:
    return tornado.web.Application([
        (r"/", Calculator),
    ])


if __name__ == "__main__":
    app = make_app()
    app.listen(8888)
    print("Сервер запущен на http://localhost:8888")
    tornado.ioloop.IOLoop.current().start()