# Student: Min Thu Kha | Student ID: 6705140031
def check_access(role: str, active: bool) -> str:
    if role == "admin" and active:
        return "granted"
    if role == "editor" and active:
        return "limited"
    return "denied"
