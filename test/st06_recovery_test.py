import unittest
import MySQLdb
import os
import time
import subprocess

class RecoveryTest(unittest.TestCase):
    def test_st06_full_automated_recovery(self):
        print("\n[ST-06] Menjalankan FULL AUTOMATED Recovery Test...")
        mysql_path = r"C:\laragon\bin\mysql\mysql-8.0.30-winx64\bin\mysqld.exe"
        original_title = "Harga sembako sudah mulai merangkak naik, diperkirakan sudah dapat berjalan dan bisa berlari tahun depan."
        
        if not os.path.exists(mysql_path):
            self.fail(f"Path MySQL tidak ditemukan di: {mysql_path}")

        db = None
        try:
            db = MySQLdb.connect(host="localhost", user="root", passwd="", db="db_berita_masapps")
            cur = db.cursor()
            new_title = "JUDUL ERROR (HARUS ROLLBACK)"
            cur.execute("UPDATE berita SET judul = %s WHERE id = 3", [new_title])
            print("[INFO] Query UPDATE dikirim ke server.")
            print("[INFO] Mematikan MySQL...")
            mysql_admin = mysql_path.replace("mysqld.exe", "mysqladmin.exe")
            os.system(f'"{mysql_admin}" -u root shutdown')
            time.sleep(3)
        except Exception as e:
            self.fail(f"Gagal koneksi awal. {e}")
        finally:
            if db: db.close()

        print("[INFO] Menyalakan kembali MySQL Laragon via Script...")
        subprocess.Popen([mysql_path], creationflags=subprocess.CREATE_NO_WINDOW)
        
        print("[INFO] Menunggu MySQL siap menyambung kembali...")
        time.sleep(10)
        
        db_new = None
        try:
            connected = False
            attempts = 0
            while not connected and attempts < 15:
                try:
                    db_new = MySQLdb.connect(host="localhost", user="root", passwd="", db="db_berita_masapps")
                    connected = True
                except:
                    time.sleep(2)
                    attempts += 1
            
            if db_new:
                cur_new = db_new.cursor()
                cur_new.execute("SELECT judul FROM berita WHERE id = 3")
                current_title = cur_new.fetchone()[0]
                self.assertEqual(current_title, original_title)
                print(f"\n[PASS] ST-06: Berhasil.")
                db_new.close()
            else:
                self.fail("Gagal menyambung kembali.")
        except Exception as e:
            self.fail(f"[FAIL] ST-06: Error. {e}")

if __name__ == "__main__":
    unittest.main()
