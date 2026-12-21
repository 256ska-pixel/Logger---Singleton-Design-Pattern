from .logger import Logger, LogLevel
from threading import Lock
from typing import TextIO
from datetime import datetime

class LoggerImpl(Logger):
    _lock = Lock()
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if not hasattr(self,"file_path"):
            self.file_path : str = None
            self.log_file : TextIO = None

    @staticmethod
    def get_instance() -> Logger:
        return LoggerImpl()

    @staticmethod
    def reset_instance() -> None:
        with LoggerImpl._lock:
            if LoggerImpl._instance is not None:
                LoggerImpl._instance.close()
                LoggerImpl._instance = None

    def log(self, level: LogLevel, message: str) -> None:
        if self.log_file is None or self.log_file.closed:
            raise RuntimeError("LogFile is not initialized")

        self.log_file.write(f"{datetime.now()} [{level}] {message}\n")

    def set_log_file(self, file_path: str) -> None:
        self.close()
        self.file_path = file_path
        self.log_file = open(file_path, "a", encoding="utf-8")
        
    def get_log_file(self) -> str:
        return self.file_path

    def flush(self) -> None:
        if self.log_file is not None and not self.log_file.closed:
            self.log_file.flush()

    def close(self) -> None:
        if self.log_file is not None and not self.log_file.closed:
            self.log_file.close()
