# Student: Min Thu Kha | Student ID: 6705140031
def validate_username(username: str) -> bool:
    if not isinstance(username, str):
        raise ValueError("Username must be text")
    if len(username) < 3 or len(username) > 20:
        raise ValueError("Username must contain 3 to 20 characters")
    if not username.replace("_", "").isalnum():
        raise ValueError("Username may contain letters, numbers, and underscores")
    return True


def validate_age(age: int) -> bool:
    if not isinstance(age, int) or isinstance(age, bool):
        raise ValueError("Age must be an integer")
    if age < 18 or age > 120:
        raise ValueError("Age must be between 18 and 120")
    return True
