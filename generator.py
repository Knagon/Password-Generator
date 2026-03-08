import string
from random import choice

def gen_password(lenght: int):
    if lenght <= 0:
        raise ValueError("Długość hasła musi być większa niż 0.")

    getting_char = string.ascii_letters + string.digits + string.punctuation
    return ''.join(choice(getting_char) for _ in range(lenght))
