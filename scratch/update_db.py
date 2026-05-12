import MySQLdb

try:
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="db_berita_masapps")
    cur = db.cursor()
    
    # 1. Update user 'mhs1' to 'mhs' or create 'mhs'
    cur.execute("DELETE FROM users WHERE username='mhs'")
    cur.execute("UPDATE users SET username='mhs', password='123' WHERE username='mhs1'")
    if cur.rowcount == 0:
        cur.execute("INSERT INTO users (username, password, nama_lengkap, role) VALUES ('mhs', '123', 'Mahasiswa Test', 'mahasiswa')")
    
    # 2. Fix constraint to RESTRICT for IT-04
    try:
        cur.execute("ALTER TABLE berita DROP FOREIGN KEY fk_berita_kategori")
    except:
        pass
    
    cur.execute("ALTER TABLE berita ADD CONSTRAINT fk_berita_kategori FOREIGN KEY (id_kategori) REFERENCES kategori(id) ON DELETE RESTRICT")
    
    db.commit()
    print("Database updated successfully.")
except Exception as e:
    print(f"Error updating database: {e}")
finally:
    if 'db' in locals():
        db.close()
