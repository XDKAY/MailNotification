from datetime import datetime
from zoneinfo import ZoneInfo

__all__ = (
    "get_current_datetime",
)


_zone = ZoneInfo(key="Europe/Moscow")

def get_current_datetime() -> str:
    return datetime.now(_zone).strftime("%d.%m.%Y  %H:%M:%S")
