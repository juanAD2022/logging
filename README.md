# 🐍 Logger en Python - Adiós `print()`, hola logging 😎

Este proyecto muestra una forma clara y reutilizable de implementar **logging en Python** para reemplazar el uso de `print()` en aplicaciones.  
Incluye:

- Carpetas organizadas
- Logs rotativos (se crean nuevos cuando uno crece demasiado)
- Diferentes niveles de mensajes (DEBUG, INFO, ERROR, etc.)
- Logs tanto en **consola** como en **archivo**

---

## 📂 Estructura del proyecto

.
├── app.py
├── configLog.py
└── log/
└── app.log (se genera automáticamente)

## ⚙️ Configuración del Logger (configLog.py)

En este archivo se define cómo se crean, almacenan y muestran los mensajes de log.  
A continuación se describen los parámetros configurables:

    MAX_FILE_SIZE :
        Tamaño máximo permitido para el archivo de log.
        Cuando se supera este tamaño, se genera un nuevo archivo automáticamente (log rotativo).

    Puedes ajustarlo:

    1 * 1024 * 1024 → 1MB

    10 * 1024 * 1024 → 10MB

    🔄 BACKUP_COUNT:
        Número de archivos antiguos que se conservarán.
        Ejemplo, si BACKUP_COUNT = 3, tendrás algo así:
            app.log
            app.log.1
            app.log.2
            app.log.3
            Los más antiguos se eliminan automáticamente.

    🎛️ Niveles configurables
        NIVEL_CONSOLE = logging.DEBUG
        NIVEL_LOG = logging.ERROR
        Variable	Afecta a	Significa
        NIVEL_CONSOLE	Consola	A partir de qué nivel se muestran mensajes en pantalla.
        NIVEL_LOG	Archivo	A partir de qué nivel se guardan mensajes en el archivo.

        Por ejemplo:

        Si NIVEL_CONSOLE = DEBUG → verás absolutamente todo en consola.

        Si NIVEL_LOG = ERROR → solo errores se guardarán en archivo.

        Esto permite:
        ✔ Ver lo que pasa en desarrollo
        ✔ Guardar solo lo importante en producción
