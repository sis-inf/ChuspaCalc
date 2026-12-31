"""
Servidor HTTP local para exponer herramientas de ChuspaCalc.

El servidor está desactivado por defecto y debe iniciarse
explícitamente para permitir integraciones externas.

Rutas disponibles:
    POST /calcular/<herramienta>: recibe un cuerpo JSON con los
        parámetros y responde con un JSON que contiene la herramienta,
        los parámetros recibidos y el resultado (por ahora ``None``).
"""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer


class ServidorChuspaCalc(BaseHTTPRequestHandler):
    """Manejador HTTP local de ChuspaCalc.

    Atiende únicamente solicitudes POST dirigidas a rutas que comienzan
    con ``/calcular/``. Cualquier otra ruta responde con código 404.
    """

    def do_POST(self) -> None:
        """Procesa solicitudes POST.

        Lee el cuerpo de la solicitud según el encabezado
        ``Content-Length``, lo interpreta como JSON en UTF-8 y responde
        con un JSON que incluye el nombre de la herramienta (el resto de
        la ruta tras ``/calcular/``), los parámetros y el resultado.

        Códigos de respuesta:
            200: el cuerpo es JSON válido; se envía la respuesta en JSON.
            400: el cuerpo no es UTF-8 válido o no es un JSON válido.
            404: la ruta no comienza con ``/calcular/``.

        Returns:
            None: la respuesta se escribe directamente en el socket.

        Raises:
            ValueError: si ``Content-Length`` no es un entero válido; este
                caso no se captura.
        """

        if not self.path.startswith("/calcular/"):
            self.send_response(404)
            self.end_headers()
            return

        longitud = int(self.headers.get("Content-Length", 0))
        datos = self.rfile.read(longitud)

        try:
            parametros = json.loads(datos.decode("utf-8"))

            respuesta = {
                "herramienta": self.path.replace("/calcular/", ""),
                "parametros": parametros,
                "resultado": None,
            }

            contenido = json.dumps(respuesta).encode("utf-8")

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(contenido)

        except (UnicodeDecodeError, json.JSONDecodeError):
            self.send_response(400)
            self.end_headers()


def iniciar_servidor(host: str = "localhost", puerto: int = 8000) -> None:
    """Inicia el servidor HTTP local.

    Por defecto solo escucha en localhost por seguridad. La función
    bloquea el hilo actual hasta que el proceso se interrumpe.

    Args:
        host: Dirección en la que escucha el servidor.
        puerto: Puerto TCP en el que escucha el servidor.

    Returns:
        None: no retorna mientras el servidor esté en ejecución.
    """

    servidor = HTTPServer((host, puerto), ServidorChuspaCalc)

    print(f"Servidor iniciado en http://{host}:{puerto}")
    servidor.serve_forever()


if __name__ == "__main__":
    iniciar_servidor()
