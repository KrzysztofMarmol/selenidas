from __future__ import annotations

from loguru import logger


def configure_logging() -> None:
    logger.remove()
    log_format = (
        "<green>{time:YYYY-MM-DD HH:mm:ss.SSS}</green> | "
        "<level>{level: <8}</level> | "
        "<cyan>{module}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
        "<level>{message}</level>"
    )
    logger.add(sink=lambda msg: print(msg, end=""), level="INFO", colorize=True, format=log_format)


__all__ = ["configure_logging", "logger"]
