from pathlib import Path
import datetime

log_file = Path("log.txt")

def log_event(event_type: str, **kwargs):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with log_file.open("a") as f:
        items = " ".join((f"{key}={value}; " for key, value in kwargs.items()))
        f.write(f"[{timestamp}] {event_type} | {items} \n")

def get_all_logs() -> list[str]:
    with log_file.open("r") as f:
        return f.readlines()
    
def get_logs_by_type(event_type: str) -> list[str]:
    all_logs = get_all_logs()
    return [log for log in all_logs if f"] {event_type} |" in log]

log_event("LOGIN", name="John", location="Poland")
log_event("READ_HISTORY", name="John", location="Poland")
log_event("LOGOUT", name="John", location="Poland")
log_event("AUTH_ERROR", name="Michael", location="Poland")
log_event("AUTH_ERROR", name="Michael", location="Germany")
log_event("AUTH_ERROR", name="Michael", location="Russia")
log_event("LOGIN", name="Michael", location="Russia")
log_event("DELETE_HISTORY", name="Michael", location="Russia")
log_event("CHECK_BALANCE", name="Michael", location="Russia")
log_event("DELETE_WALLET_ERROR", name="Michael", location="Russia")
log_event("DELETE_WALLET_ERROR", name="Michael", location="Russia")
log_event("DELETE_WALLET", name="Michael", location="Russia")
log_event("CHANGE_PASSWORD", name="Michael", location="Russia")
log_event("LOGOUT", name="Michael", location="Russia")
log_event("AUTH_ERROR", name="John", location="Poland")
log_event("AUTH_ERROR", name="Michael", location="Poland")
log_event("AUTH_ERROR", name="Michael", location="Poland")