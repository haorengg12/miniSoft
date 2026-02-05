import os

# 默认配置
DEBUG = True
SECRET_KEY = os.environ.get('SECRET_KEY', 'dev_key')
