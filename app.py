from configLog import getlogger

logger = getlogger()

def division(a, b):
    logger.info(f"Realizando división {a} / {b}")
    try:
        result = a / b
        logger.info(f"Resultado: {result}")
        return result
    except ZeroDivisionError:
        logger.error("Error: División entre cero", exc_info=True)

def main():
    logger.debug("Aplicación iniciada")
    division(10, 0)
    division(10, 2)

if __name__ == "__main__":
    main()
