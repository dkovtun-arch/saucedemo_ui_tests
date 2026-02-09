import logging
import os
from logging.handlers import MemoryHandler, RotatingFileHandler
from pathlib import Path

_memory_handler: MemoryHandler | None = None
_file_handler: RotatingFileHandler | None = None


def _resolve_log_level() -> int:
    value = os.getenv("LOG_LEVEL", "INFO").strip().upper()
    return getattr(logging, value, logging.INFO)


def _resolve_log_file() -> Path:
    default_path = Path(__file__).resolve().parents[1] / "reports" / "run.log"
    return Path(os.getenv("LOG_FILE", str(default_path)))


def _resolve_rotation() -> tuple[int, int]:
    max_bytes = int(os.getenv("LOG_MAX_BYTES", "1000000"))
    backup_count = int(os.getenv("LOG_BACKUP_COUNT", "3"))
    return max_bytes, backup_count


def _log_only_on_fail() -> bool:
    value = os.getenv("LOG_ONLY_ON_FAIL", "false").strip().lower()
    return value in {"1", "true", "yes"}


def get_logger(name: str) -> logging.Logger:
    global _memory_handler
    global _file_handler

    logger = logging.getLogger(name)
    if not logger.handlers:
        formatter = logging.Formatter(
            "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
        )

        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

        log_file = _resolve_log_file()
        log_file.parent.mkdir(parents=True, exist_ok=True)
        max_bytes, backup_count = _resolve_rotation()
        _file_handler = RotatingFileHandler(
            log_file, maxBytes=max_bytes, backupCount=backup_count, encoding="utf-8"
        )
        _file_handler.setFormatter(formatter)

        if _log_only_on_fail():
            _memory_handler = MemoryHandler(
                capacity=10000,
                flushLevel=logging.CRITICAL + 1,
                target=_file_handler,
            )
            _memory_handler.flushOnClose = False
            logger.addHandler(_memory_handler)
        else:
            logger.addHandler(_file_handler)

        logger.setLevel(_resolve_log_level())
        logger.propagate = False
    return logger


def configure_logging() -> None:
    global _memory_handler
    global _file_handler

    _memory_handler = None
    _file_handler = None

    for logger_name, logger_obj in logging.Logger.manager.loggerDict.items():
        if isinstance(logger_obj, logging.Logger):
            for handler in list(logger_obj.handlers):
                logger_obj.removeHandler(handler)
                handler.close()

    if _log_only_on_fail():
        log_file = _resolve_log_file()
        log_file.parent.mkdir(parents=True, exist_ok=True)
        log_file.write_text("")


def reset_logs() -> None:
    if _memory_handler:
        _memory_handler.buffer.clear()


def flush_logs() -> None:
    if _memory_handler:
        _memory_handler.flush()
    if _file_handler:
        _file_handler.flush()
