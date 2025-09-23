from http.server import BaseHTTPRequestHandler, HTTPServer
import os

HTML_FILE_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "templates", "contacts.html")

# Для начала определим настройки запуска
hostName = "localhost"  # Адрес для доступа по сети
serverPort = 8080  # Порт для доступа по сети


class MyServer(BaseHTTPRequestHandler):
    """Класс, который отвечает за обработку входящих запросов """

    def do_GET(self):
        """ Метод для обработки входящих GET-запросов """

        try:
            with open(HTML_FILE_PATH, 'r', encoding="utf-8") as file_html:
                content = file_html.read()

            self.send_response(200)  # Отправка кода ответа
            self.send_header("Content-type", "text/html")  # Отправка типа данных, который будет передаваться
            self.end_headers()  # Завершение формирования заголовков ответа
            self.wfile.write(bytes(content, "utf-8"))  # Тело ответа

        except FileNotFoundError as e:  # если файл не найден выдает ошибку
            self.send_response(404)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(bytes("<html><body><h1>Error: contacts.html not found</h1></body></html>", "utf-8"))

    def do_POST(self):
        """Метод для обработки POST-запроса"""
        content_length = int(self.headers['Content-Length'])
        body = self.rfile.read(content_length)
        print(body)
        self.send_response(200)
        self.end_headers()


if __name__ == "__main__":

    webServer = HTTPServer((hostName, serverPort), MyServer)
    print("Server started http://%s:%s" % (hostName, serverPort))

    try:
        # Cтарт веб-сервера в бесконечном цикле прослушивания входящих запросов
        webServer.serve_forever()
    except KeyboardInterrupt:
        # Корректный способ остановить сервер в консоли через сочетание клавиш Ctrl + C
        pass

    # Корректная остановка веб-сервера, чтобы он освободил адрес и порт в сети, которые занимал
    webServer.server_close()
    print("Server stopped.")
