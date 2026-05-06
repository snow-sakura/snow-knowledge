import logging
import os
from datetime import datetime
from pathlib import Path

class TestLogger:
    def __init__(self, log_dir="logs", log_level=logging.INFO):
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(exist_ok=True)
        self.log_level = log_level
        self.logger = None
        self.setup_logger()

    def setup_logger(self):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        log_file = self.log_dir / f"test_run_{timestamp}.log"
        
        self.logger = logging.getLogger("test_framework")
        self.logger.setLevel(self.log_level)
        
        if self.logger.handlers:
            self.logger.handlers.clear()
        
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        console_handler = logging.StreamHandler()
        console_handler.setLevel(self.log_level)
        console_handler.setFormatter(formatter)
        self.logger.addHandler(console_handler)
        
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setLevel(self.log_level)
        file_handler.setFormatter(formatter)
        self.logger.addHandler(file_handler)
        
        self.logger.info(f"日志系统初始化完成，日志文件: {log_file}")

    def get_logger(self):
        return self.logger

def setup_test_logging(log_level=logging.INFO):
    return TestLogger(log_level=log_level).get_logger()

logger = setup_test_logging()