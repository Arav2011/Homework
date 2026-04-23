# ...existing code...
# ...existing code...

from datetime import datetime
import calendar

def get_current_month():
    """Return (month_number, month_name)"""
    now = datetime.now()
    return now.month, calendar.month_name[now.month]

if __name__ == "__main__":
    month_num, month_name = get_current_month()
    print(f"Current month: {month_name} ({month_num})")
