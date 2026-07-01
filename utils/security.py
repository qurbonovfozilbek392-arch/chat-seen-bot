import bcrypt


def hash_pin(pin: str) -> str:
    return bcrypt.hashpw(
        pin.encode(),
        bcrypt.gensalt()
    ).decode()


def verify_pin(pin: str, hashed_pin: str) -> bool:
    return bcrypt.checkpw(
        pin.encode(),
        hashed_pin.encode()
    )
