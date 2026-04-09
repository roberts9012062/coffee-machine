"""
数据库配置示例文件
将此文件复制为 db_config.py 并填入实际的数据库连接信息
"""

# 数据库连接参数 - 示例配置
db_params = {
    'host': 'localhost',  # 替换为你的数据库主机
    'port': 5432,         # 替换为你的数据库端口
    'database': 'your_db_name',  # 替换为你的数据库名
    'user': 'your_username',     # 替换为你的数据库用户名
    'password': 'your_password'  # 替换为你的数据库密码
}

# 或者从环境变量获取配置
import os

def get_db_params():
    return {
        'host': os.getenv('DB_HOST', 'localhost'),
        'port': int(os.getenv('DB_PORT', 5432)),
        'database': os.getenv('DB_NAME', 'your_db_name'),
        'user': os.getenv('DB_USER', 'your_username'),
        'password': os.getenv('DB_PASSWORD', 'your_password')
    }