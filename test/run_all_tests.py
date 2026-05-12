import unittest
import os

loader = unittest.TestLoader()
suite = loader.discover(start_dir='test', pattern='it*_test.py')

if __name__ == "__main__":
    print("=== MEMULAI SEMUA PENGUJIAN SELENIUM (MASAPPS) ===\n")
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite)
    print("\n=== PENGUJIAN SELESAI ===")
