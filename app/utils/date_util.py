from datetime import datetime

def now_iso() -> str:
    return datetime.utcnow().isoformat()

def format_date(dt: datetime, fmt="%Y-%m-%d") -> str:
    return dt.strftime(fmt)
