
"""Pruebas para el cálculo de transformadores monofásicos."""

import pytest

from chuspacalc.modulos.electrica.transformadores import (
    calcular_transformador_monofasico,
)
from chuspacalc.modulos.matematicas.error_validacion import ErrorValidacion


def test_calcular_transformador_monofasico_caso_normal():
    resultado = calcular_transformador_monofasico(220, 110, 1100)

    assert resultado["relacion_transformacion"] == 2.0
    assert resultado["corriente_primaria"] == 5.0
    assert resultado["corriente_secundaria"] == 10.0
    assert resultado["unidad_corriente"] == "A"


@pytest.mark.parametrize(
    ("v_primario", "v_secundario", "potencia_aparente"),
    [
        (0, 110, 1100),
        (-5, 110, 1100),
        (float("inf"), 110, 1100),
        (220, 0, 1100),
        (220, -5, 1100),
        (220, float("inf"), 1100),
        (220, 110, 0),
        (220, 110, -5),
        (220, 110, float("inf")),
    ],
)
def test_calcular_transformador_monofasico_rechaza_datos_invalidos(
    v_primario, v_secundario, potencia_aparente
):
    with pytest.raises(ErrorValidacion):
        calcular_transformador_monofasico(
            v_primario, v_secundario, potencia_aparente
        )


def test_calcular_transformador_monofasico_rechaza_resultado_no_representable():
    with pytest.raises(ErrorValidacion):
        calcular_transformador_monofasico(220, 1e-10, 1e308)
