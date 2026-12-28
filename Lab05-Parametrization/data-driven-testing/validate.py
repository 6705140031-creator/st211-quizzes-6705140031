# Student: Min Thu Kha | Student ID: 6705140031
def is_valid_login(username: str, password: str) -> bool:
    return bool(username.strip()) and len(password) >= 8
