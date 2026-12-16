import secrets, string


def code_generator():
    chars: str = string.ascii_letters + string.digits
    code: str = "".join(secrets.choice(chars) for _ in range(8))
    return code
