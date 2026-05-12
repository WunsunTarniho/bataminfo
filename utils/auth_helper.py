from werkzeug.security import generate_password_hash, check_password_hash

def verifikasi_login(username, password, user_data):
    """
    Memverifikasi apakah input username dan password cocok dengan data dari database.
    Mendukung verifikasi password ter-hash (IT-01).
    """
    if user_data:
        if username == user_data['username']:
            # Cek apakah password di database ter-hash atau plain text (untuk migrasi)
            db_password = user_data['password']
            if db_password.startswith('scrypt:') or db_password.startswith('pbkdf2:sha256:'):
                return check_password_hash(db_password, password)
            else:
                # Fallback untuk plain text jika belum di-hash
                return db_password == password
    return False