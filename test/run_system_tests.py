import unittest
import os

loader = unittest.TestLoader()
suite = loader.discover(start_dir='test', pattern='st*_test.py')

if __name__ == "__main__":
    print("="*60)
    print("   MASTER RUNNER: SYSTEM TESTING (ST-01 s/d ST-06)")
    print("="*60 + "\n")
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite)
    print("\n" + "="*60)
    print("   PENGUJIAN SYSTEM TEST SELESAI")
    print("="*60)
