import random
import string


def _random_string(length: int) -> str:
    letters = string.ascii_letters
    return "".join(random.choice(letters) for _ in range(length))


def generate_checkout_data() -> dict:
    return {
        "first_name": _random_string(6),
        "last_name": _random_string(8),
        "postal_code": str(random.randint(10000, 99999)),
    }
