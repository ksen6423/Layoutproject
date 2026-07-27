from http.server import BaseHTTPRequestHandler, HTTPServer

hostName = "localhost"
serverPort = 8080


class MyServer(BaseHTTPRequestHandler):
    """
        Специальный класс, который отвечает за
        обработку входящих запросов от клиентов
    """
    def do_GET(self):
        """ Метод для обработки входящих GET-запросов """
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        try:
            with open('templates/contacts.html', 'r', encoding='UTF-8') as file:
                html_contacts = file.read()
            self.wfile.write(bytes(html_contacts, "utf-8"))

        except FileNotFoundError:
            self.send_error(404, "Файл не найден")

        except Exception as e:
            self.send_error(500, f"Ошибка сервера: {str(e)}")

    def handle_404(self):
        self.send_response(404)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(b"<h1>404 Not Found</h1>")

    def handle_500(self):
        self.send_response(500)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(b"<h1>500 Internal Server Error</h1>")

    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length).decode('utf-8')
        print(body)  # вывод данных формы в консоль
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        with open('templates/contacts.html', 'r', encoding='utf-8') as file:
            self.wfile.write(file.read().encode('utf-8'))


if __name__ == "__main__":
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print("Server started http://%s:%s" % (hostName, serverPort))
    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        pass
    webServer.server_close()
    print("Server stopped.")
