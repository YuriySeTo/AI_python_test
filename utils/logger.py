import logging
import sys


def get_logger(name):
    """
    Эта функция настраивает и возвращает логгер.
    """
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(logging.INFO)

        # Создаем обработчик для вывода в консоль
        handler = logging.StreamHandler(sys.stdout)
        handler.setLevel(logging.INFO)

        # Создаем форматер и добавляем его в обработчик
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)

        # Добавляем обработчик в логгер
        logger.addHandler(handler)

    return logger
