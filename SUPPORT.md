# Soporte

Esta guía explica dónde buscar ayuda con ChuspaCalc y qué información incluir para que te podamos ayudar más rápido.

## 1. Busca primero la respuesta

- [Manual de Usuario](docs/usuario/): guías paso a paso de instalación, interfaz gráfica, servidor HTTP local y más.
- [Solución de problemas y FAQ](docs/usuario/18-solucion-de-problemas-y-faq/README.md): errores frecuentes y cómo resolverlos.
- [Guía de contribución](CONTRIBUTING.md): cómo colaborar con el proyecto.

## 2. Elige cómo escribirnos

| Situación | Qué hacer |
|---|---|
| Algo falla o da un resultado incorrecto | Abre un [Issue de tipo bug](https://github.com/sis-inf/ChuspaCalc/issues/new?template=bug.md) |
| Tienes una duda de uso que no está en la documentación | Abre un [Issue de tipo docs](https://github.com/sis-inf/ChuspaCalc/issues/new?template=docs.md) describiendo tu duda |
| Quieres proponer una mejora | Abre un [Issue de tipo feature](https://github.com/sis-inf/ChuspaCalc/issues/new?template=feature.md) |
| Encontraste un problema de seguridad | Usa la plantilla [security](https://github.com/sis-inf/ChuspaCalc/issues/new?template=security.md) |

Antes de abrir un Issue, revisa que no exista uno igual.

## 3. Datos mínimos de diagnóstico

Incluye siempre:

1. La salida de este comando:

   
   python -m chuspacalc version
   

2. Tu sistema operativo y su versión (por ejemplo, Windows 11 o Ubuntu 24.04).
3. Los pasos exactos para reproducir el problema.
4. Lo que esperabas que pasara y lo que pasó realmente.
5. El mensaje de error completo, copiado como texto, o una captura de pantalla.

Sin esta información puede ser difícil reproducir el problema.

## 4. Alcance del soporte

- ChuspaCalc lo mantiene la organización SIS-INF; no se garantiza un tiempo de respuesta.
- Se atienden problemas reproducibles con Python 3.10 o superior.
- No se da soporte a código modificado localmente ni a consultas generales ajenas al proyecto.