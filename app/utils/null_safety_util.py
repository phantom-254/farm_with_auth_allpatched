def get_value(d: dict, key: str, default=None):
    return d[key] if key in d else default
