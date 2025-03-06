from app import Calculator, make_app
import unittest
import tornado.testing
import tornado.web
import json
import sys
import os

# Добавляем путь к папке src в sys.path
sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            '../src')))

# Импортируем код из src


class TestCalculator(tornado.testing.AsyncHTTPTestCase):
    def get_app(self):
        return make_app()

    def test_add(self):
        response = self.fetch('/?a=2&b=3&operation=add')
        self.assertEqual(response.code, 200)
        self.assertEqual(json.loads(response.body), {"result": 5})

    def test_subtract(self):
        response = self.fetch('/?a=5&b=3&operation=subtract')
        self.assertEqual(response.code, 200)
        self.assertEqual(json.loads(response.body), {"result": 2})

    def test_multiply(self):
        response = self.fetch('/?a=2&b=3&operation=multiply')
        self.assertEqual(response.code, 200)
        self.assertEqual(json.loads(response.body), {"result": 6})

    def test_divide(self):
        response = self.fetch('/?a=6&b=3&operation=divide')
        self.assertEqual(response.code, 200)
        self.assertEqual(json.loads(response.body), {"result": 2})

    def test_divide_by_zero(self):
        response = self.fetch('/?a=6&b=0&operation=divide')
        self.assertEqual(response.code, 400)
        self.assertEqual(json.loads(response.body), {"error": "Деление на 0"})

    def test_invalid_operation(self):
        response = self.fetch('/?a=2&b=3&operation=invalid')
        self.assertEqual(response.code, 400)
        self.assertEqual(
            json.loads(
                response.body), {
                "error": "Неверная операция"})

    def test_invalid_arguments(self):
        response = self.fetch('/?a=abc&b=3&operation=add')
        self.assertEqual(response.code, 400)
        self.assertEqual(
            json.loads(
                response.body), {
                "error": "Неверные аргументы"})


if __name__ == "__main__":
    unittest.main()


class TestCalculator(tornado.testing.AsyncHTTPTestCase):
    def get_app(self):
        return make_app()

    def test_add(self):
        response = self.fetch('/?a=2&b=3&operation=add')
        self.assertEqual(response.code, 200)
        self.assertEqual(json.loads(response.body), {"result": 5})

    def test_subtract(self):
        response = self.fetch('/?a=5&b=3&operation=subtract')
        self.assertEqual(response.code, 200)
        self.assertEqual(json.loads(response.body), {"result": 2})

    def test_multiply(self):
        response = self.fetch('/?a=2&b=3&operation=multiply')
        self.assertEqual(response.code, 200)
        self.assertEqual(json.loads(response.body), {"result": 6})

    def test_divide(self):
        response = self.fetch('/?a=6&b=3&operation=divide')
        self.assertEqual(response.code, 200)
        self.assertEqual(json.loads(response.body), {"result": 2})

    def test_divide_by_zero(self):
        response = self.fetch('/?a=6&b=0&operation=divide')
        self.assertEqual(response.code, 400)
        self.assertEqual(json.loads(response.body), {"error": "Деление на 0"})

    def test_invalid_operation(self):
        response = self.fetch('/?a=2&b=3&operation=invalid')
        self.assertEqual(response.code, 400)
        self.assertEqual(
            json.loads(
                response.body), {
                "error": "Неверная операция"})

    def test_invalid_arguments(self):
        response = self.fetch('/?a=abc&b=3&operation=add')
        self.assertEqual(response.code, 400)
        self.assertEqual(
            json.loads(
                response.body), {
                "error": "Неверные аргументы"})


if __name__ == "__main__":
    unittest.main()
