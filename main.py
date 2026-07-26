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


if __name__ == "__main__":
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print("Server started http://%s:%s" % (hostName, serverPort))
    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        pass
    webServer.server_close()
    print("Server stopped.")
