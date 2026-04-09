import json
import re

def parse_widget_state(value):
    """Безопасно парсит строку состояния виджета в JSON."""
    if isinstance(value, str):
        try:
            return json.loads(value)
        except json.JSONDecodeError:
            return value
    return value

def extract_coupon_info(data: dict) -> dict:
    """Извлекает данные о купоне из ответа API."""
    coupon = {}
    widget_states = data.get('widgetStates', {})
    
    for key, value in widget_states.items():
        if 'actionStepsMulti' in key:
            parsed = parse_widget_state(value)
            if not isinstance(parsed, dict):
                continue
                
            coupon_data = parsed.get('coupon')
            if coupon_data:
                coupon.update({
                    'code': coupon_data.get('code', {}).get('text'),
                    'apply_text': coupon_data.get('applyText', {}).get('text'),
                    'apply_action': coupon_data.get('action', {}).get('link')
                })
            
            # Извлекаем дедлайн
            timer = parsed.get('badgeTimer', {}).get('timer', {})
            if timer:
                coupon['deadline'] = timer.get('deadlineTimestamp')
    return coupon

def get_all_products(data: dict) -> list:
    """Собирает список всех продуктов из плитки."""
    widget_states = data.get('widgetStates', {})
    for key, value in widget_states.items():
        if 'tileGridDesktop' in key:
            parsed = parse_widget_state(value)
            return parsed.get('items', []) if isinstance(parsed, dict) else []
    return []

def extract_discount_from_title(title: str) -> int:
    """Парсит процент скидки из текста заголовка."""
    patterns = [r'скидка\s*(\d+)%', r'(\d+)\s*%']
    for pat in patterns:
        match = re.search(pat, title, re.IGNORECASE)
        if match:
            return int(match.group(1))
    return 0