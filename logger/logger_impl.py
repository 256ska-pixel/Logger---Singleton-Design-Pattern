from .logger import Logger, LogLevel


class LoggerImpl(Logger):

    @staticmethod
    def get_instance() -> Logger:
        return LoggerImpl()

    @staticmethod
    def reset_instance() -> None:
        pass

    def log(self, level: LogLevel, message: str) -> None:
        pass

    def set_log_file(self, file_path: str) -> None:
        pass

    def get_log_file(self) -> str:
        return None

    def flush(self) -> None:
        pass

    def close(self) -> None:
        pass
