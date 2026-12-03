import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs


class Procesador(BaseHTTPRequestHandler):
    def do_GET(self):
        ruta = urlparse(self.path)
        if ruta.path == "/calcular":
            parametros = parse_qs(ruta.query)
            try:
                cantidad = int(parametros["cantidad"][0])
                precio = float(parametros["precio"][0])
                if cantidad < 0 or precio < 0:
                    raise ValueError()
                subtotal = cantidad * precio
                resultado = {
                    "cantidad": cantidad,
                    "precio": precio,
                    "subtotal": subtotal
                }
                self.responder(200, resultado)
            except (KeyError, ValueError, IndexError):
                self.responder(400, {
                    "error": "cantidad o precio incorrectos"
                })
        else:
            self.responder(404, {
                "error": "ruta no encontrada"
            })
    def responder(self, codigo, datos):
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(datos).encode("utf-8"))
if __name__ == "__main__":
    servidor = ThreadingHTTPServer(
        ("0.0.0.0", 5001), Procesador
    )
    print("servicio procesad iniciado en el puerto 5001")
    servidor.serve_forever()