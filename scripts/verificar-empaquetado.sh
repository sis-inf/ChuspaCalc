#!/usr/bin/env bash
# Verificación smoke del ejecutable empaquetado de ChuspaCalc.
set -euo pipefail

TAMANO_MIN=$((1024 * 1024))          # 1 MiB
TAMANO_MAX=$((500 * 1024 * 1024))    # 500 MiB
LIMITE="${TIEMPO_LIMITE:-60}"        # segundos por comando

uso() {
    cat <<AYUDA
Uso: $0 [--help] RUTA_BINARIO

Comprueba el ejecutable empaquetado (por ejemplo, dist/chuspacalc):
existencia, permiso de ejecución, tamaño razonable, '--version' y 'listar'.

Variables de entorno:
  TIEMPO_LIMITE     segundos máximos por comando (por defecto 60)
  QT_QPA_PLATFORM   plataforma Qt (por defecto offscreen)

Códigos de salida: 0 correcto, 1 verificación fallida, 2 uso incorrecto.
AYUDA
}

fallar() {
    echo "ERROR: $*" >&2
    exit 1
}

ejecutar() {
    local salida codigo=0
    echo "Ejecutando: $BINARIO $*"
    salida="$(timeout --kill-after=5 "$LIMITE" "$BINARIO" "$@" 2>&1 </dev/null)" || codigo=$?
    if [[ $codigo -eq 124 || $codigo -eq 137 ]]; then
        fallar "'$*' no terminó en ${LIMITE}s (código $codigo)."
    fi
    if [[ $codigo -ne 0 ]]; then
        printf '%s\n' "$salida" >&2
        fallar "'$*' terminó con código $codigo."
    fi
    [[ -n "${salida//[[:space:]]/}" ]] || fallar "'$*' no produjo salida."
    printf '%s\n' "$salida"
}

if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
    uso
    exit 0
fi

if [[ $# -ne 1 ]]; then
    uso >&2
    exit 2
fi

BINARIO="$1"
# Sin barra, la shell buscaría el comando en el PATH.
[[ "$BINARIO" == */* ]] || BINARIO="./$BINARIO"

[[ -f "$BINARIO" ]] || fallar "no existe el ejecutable: $BINARIO"
[[ -x "$BINARIO" ]] || fallar "sin permiso de ejecución: $BINARIO"

tamano="$(wc -c <"$BINARIO")"
tamano="${tamano//[[:space:]]/}"
if ((tamano < TAMANO_MIN || tamano > TAMANO_MAX)); then
    fallar "tamaño fuera de rango: $tamano bytes (esperado $TAMANO_MIN-$TAMANO_MAX)."
fi
echo "Tamaño: $tamano bytes"

export QT_QPA_PLATFORM="${QT_QPA_PLATFORM:-offscreen}"

ejecutar --version
ejecutar listar

echo "OK: el ejecutable pasó la verificación smoke."
