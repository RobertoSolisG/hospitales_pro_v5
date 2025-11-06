from datetime import datetime, date
def serialize_model(obj: dict):
    def conv(v):
        if isinstance(v, (datetime, date)):
            return v.isoformat()
        return v
    def recurse(o):
        if isinstance(o, dict):
            return {k: recurse(v) for k,v in o.items()}
        if isinstance(o, list):
            return [recurse(i) for i in o]
        return conv(o)
    return recurse(obj)
