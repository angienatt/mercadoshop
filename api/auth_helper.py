import hashlib
import secrets

def generate_password_hash(password: str) -> str:
    """Genera un hash scrypt de la contraseña compatible con el formato estándar de Werkzeug."""
    salt = secrets.token_hex(8)  # Salt de 16 caracteres hexadecimales
    n = 32768
    r = 8
    p = 1
    dk = hashlib.scrypt(
        password.encode('utf-8'),
        salt=salt.encode('utf-8'),
        n=n,
        r=r,
        p=p,
        dklen=64,
        maxmem=128 * 1024 * 1024
    )
    return f"scrypt:{n}:{r}:{p}${salt}${dk.hex()}"

def check_password_hash(hash_str: str, password: str) -> bool:
    """Verifica si la contraseña ingresada coincide con el hash almacenado."""
    if not hash_str or not hash_str.startswith("scrypt:"):
        return False
    try:
        parts = hash_str.split("$")
        if len(parts) != 3:
            return False
        header, salt, hash_hex = parts
        
        # Parsear parámetros de scrypt (scrypt:N:r:p)
        header_parts = header.split(":")
        n = int(header_parts[1])
        r = int(header_parts[2])
        p = int(header_parts[3])
        
        dk = hashlib.scrypt(
            password.encode('utf-8'),
            salt=salt.encode('utf-8'),
            n=n,
            r=r,
            p=p,
            dklen=64,
            maxmem=128 * 1024 * 1024
        )
        return dk.hex() == hash_hex
    except Exception as e:
        print(f"Error verificando contraseña: {e}")
        return False
