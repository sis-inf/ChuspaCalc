# syntax=docker/dockerfile:1

# Imagen reproducible para ejecutar la CLI, el servidor local y las pruebas
# headless (pytest-qt) de ChuspaCalc en un entorno Linux limpio.
FROM python:3.12-slim

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1
ENV QT_QPA_PLATFORM=offscreen

# Bibliotecas mínimas del sistema requeridas por PySide6 en modo offscreen.
# libegl1 y libfontconfig1 completan las dependencias directas de QtGui.
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        libgl1 \
        libglib2.0-0 \
        libdbus-1-3 \
        libxkbcommon0 \
        libegl1 \
        libfontconfig1 \
    && rm -rf /var/lib/apt/lists/*

# Usuario sin privilegios para ejecutar la aplicación y las pruebas.
RUN useradd --create-home --user-group --shell /bin/bash chuspacalc \
    && mkdir -p /app \
    && chown chuspacalc:chuspacalc /app

WORKDIR /app

# Dependencias del proyecto declaradas en pyproject.toml.
COPY --chown=chuspacalc:chuspacalc pyproject.toml ./
COPY --chown=chuspacalc:chuspacalc src ./src
RUN pip install --no-cache-dir . \
    && pip install --no-cache-dir ".[dev]"

# Recursos necesarios para ejecutar la suite de pruebas dentro del contenedor.
COPY --chown=chuspacalc:chuspacalc tests ./tests
COPY --chown=chuspacalc:chuspacalc scripts ./scripts
COPY --chown=chuspacalc:chuspacalc Makefile ./

USER chuspacalc

ENTRYPOINT ["python", "-m", "chuspacalc"]
CMD []
