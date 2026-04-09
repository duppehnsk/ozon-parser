import os

# Настройки запросов
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:148.0) Gecko/20100101 Firefox/148.0',
    'Accept': 'application/json',
    'x-o3-app-name': 'dweb_client',
    'Content-Type': 'application/json',
    'Connection': 'keep-alive',
}

# ВАЖНО: На GitHub лучше не выкладывать живые куки. 
# Можно вынести их в переменные окружения.
COOKIES = {
    '__Secure-ETC': os.getenv('OZON_ETC', '1b4e78df6971...'),
    '__Secure-access-token': os.getenv('OZON_TOKEN', '11.0.qZ-1oj...'),
    # ... остальные куки
}

# Параметры парсинга
START_ID = 4140855
END_ID = 4141100
MAX_WORKERS = 2
MIN_DISCOUNT_THRESHOLD = 60