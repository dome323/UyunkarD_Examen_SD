import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs, urlencode
from urllib.request import urlopen
from urllib.error import HTTPError, URLError

PROCESADOR = os.getenv("PROCESADOR_URL", "http://procesador:5001")
class Entrada(BaseHTTPRequestHandler):
    def do_GET(self):
        ruta = urlparse(self.path)
        if ruta.path == "/subtotal":
            parametros = parse_qs(ruta.query)
            try:
                cantidad = parametros["cantidad"][0]
                precio = parametros["precio"][0]
                datos = urlencode({
                    "cantidad": cantidad,
                    "precio": precio
                })
                url = f"{PROCESADOR}/calcular?{datos}"
                with urlopen(url, timeout=5) as respuesta:
                    resultado = json.load(respuesta)
                self.responder(200, resultado)
            except (KeyError, IndexError):
                self.responder(400, {
                    "error": "se debe ingresar la cantidad y el precio"
                })
            except HTTPError as error:
                self.responder(error.code, {
                    "error": "los datos son incorrectos"
                })

            except (URLError, TimeoutError, ValueError):
                self.responder(502, {
                    "error": "no se logro conectar el servicio procesador"
                })
        else:
            self.responder(404, {
                "error": "no se encontro la ruta"
            })
    def responder(self, codigo, datos):
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(datos).encode("utf-8"))
if __name__ == "__main__":

    servidor = ThreadingHTTPServer(
        ("0.0.0.0", 5000), Entrada)
    print("serviico de entrada se inicio en el puerto 5000")
    servidor.serve_forever()