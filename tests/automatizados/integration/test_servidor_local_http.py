"""Pruebas de integración HTTP del servidor local de ChuspaCalc."""

import json
from http.server import HTTPServer
from threading import Thread
from urllib.error import HTTPError
from urllib.request import Request, urlopen

import pytest

from chuspacalc.api.servidor_local import ServidorChuspaCalc


@pytest.fixture
def servidor_http():
    """Levanta un servidor HTTP local y lo cierra al finalizar."""
    servidor = HTTPServer(
        ("127.0.0.1", 0),
        ServidorChuspaCalc,
    )

    hilo = Thread(
        target=servidor.serve_forever,
        daemon=True,
    )
    hilo.start()

    host, puerto = servidor.server_address
    url_base = f"http://{host}:{puerto}"

    yield url_base

    servidor.shutdown()
    servidor.server_close()
    hilo.join(timeout=2)


def test_post_calculo_valido_responde_200_y_json(servidor_http):
    """Verifica que una petición válida devuelva 200 y JSON."""
    datos = {"valor": 10}
    cuerpo = json.dumps(datos).encode("utf-8")

    solicitud = Request(
        f"{servidor_http}/calcular/suma",
        data=cuerpo,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    with urlopen(solicitud) as respuesta:
        assert respuesta.status == 200
        assert respuesta.headers["Content-Type"] == "application/json"

        contenido = json.loads(respuesta.read().decode("utf-8"))

    assert contenido["herramienta"] == "suma"
    assert contenido["parametros"] == datos
    assert contenido["resultado"] is None


def test_post_ruta_invalida_responde_404(servidor_http):
    """Verifica que una ruta inválida devuelva 404."""
    solicitud = Request(
        f"{servidor_http}/ruta-invalida",
        data=b"{}",
        method="POST",
    )

    with pytest.raises(HTTPError) as error:
        urlopen(solicitud)

    assert error.value.code == 404


def test_post_json_malformado_responde_400(servidor_http):
    """Verifica que un JSON malformado devuelva 400."""
    solicitud = Request(
        f"{servidor_http}/calcular/suma",
        data=b"{json-malformado",
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    with pytest.raises(HTTPError) as error:
        urlopen(solicitud)

    assert error.value.code == 400


def test_post_cuerpo_no_utf8_responde_400(servidor_http):
    """Verifica que un cuerpo que no es UTF-8 válido devuelva 400."""
    solicitud = Request(
        f"{servidor_http}/calcular/conversion-bases",
        data=b"\xff\xfe",
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    with pytest.raises(HTTPError) as error:
        urlopen(solicitud)

    assert error.value.code == 400
