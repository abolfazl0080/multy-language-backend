

from datetime import datetime, timedelta
import pytz


def code_is_valid(created):
    timezone = pytz.timezone('UTC')
    now = datetime.now(timezone)
    forget_created = created.replace(tzinfo=timezone)
    if forget_created + timedelta(minutes=6) >= now:
        return True
    return False