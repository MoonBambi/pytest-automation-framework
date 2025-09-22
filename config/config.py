import os

class Config:
    ENV_URLS = {
        "dev": "http://localhost:8080",       # 开发环境
        "test": "http://192.168.1.100:8080",  # 测试环境
        "prod": "https://api.yourcompany.com" # 生产环境 (通常不用自动化测)
    }

    #当前使用的环境
    CURRENT_ENV=os.getenv("TEST_EVN","dev")

    @classmethod
    def get_baseUrl(cls):
        return cls.ENV_URLS[cls.CURRENT_ENV]
    
config=Config()