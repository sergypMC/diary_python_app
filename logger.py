import logging
import os
from logging.handlers import TimedRotatingFileHandler

# 确保日志目录存在
log_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'logs')
os.makedirs(log_dir, exist_ok=True)

# 创建日志器
logger = logging.getLogger('diary_app')
logger.setLevel(logging.DEBUG)

# 定义日志格式
formatter = logging.Formatter('[%(levelname)s] %(message)s')

# 创建按时间旋转的文件处理器，每天一个新文件，保留7天
import datetime
today = datetime.datetime.now().strftime('%Y-%m-%d-%H-%M-%S')
file_handler = TimedRotatingFileHandler(
    os.path.join(log_dir, f'log-{today}.log'),
    when='midnight',
    interval=1,
    backupCount=7,
    encoding='utf-8'
)
file_handler.setFormatter(formatter)
file_handler.setLevel(logging.INFO)

# 创建控制台处理器
console_formatter = logging.Formatter('[%(levelname)s] %(message)s')
console_handler = logging.StreamHandler()
console_handler.setFormatter(console_formatter)
console_handler.setLevel(logging.DEBUG)

# 添加处理器到日志器
logger.addHandler(file_handler)
logger.addHandler(console_handler)

# 记录日志系统加载完成
logger.info('日志系统加载完成')

if __name__ == '__main__':
    # 测试日志
    logger.debug('调试信息')
    logger.info('普通信息')
    logger.warning('警告信息')
    logger.error('错误信息')
    logger.critical('严重错误信息')