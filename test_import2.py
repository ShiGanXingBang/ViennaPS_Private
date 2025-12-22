import sys
import os

# Add the viennals directory to PATH so dependent DLLs can be found
viennals_dir = r"E:\Users\anaconda3\Lib\site-packages\viennals"
if viennals_dir not in os.environ['PATH']:
    os.environ['PATH'] = viennals_dir + os.pathsep + os.environ['PATH']

print("Updated PATH:")
print(os.environ['PATH'][:200], "...")
print()

# Try importing now
try:
    print("Attempting to import viennals...")
    import viennals as ls
    print("Success!")
except ImportError as e:
    print(f"Failed: {e}")
    
    # Try loading the PYD directly
    import ctypes
    pyd_path = r"E:\Users\anaconda3\Lib\site-packages\viennals\_core.cp312-win_amd64.pyd"
    print(f"\nTrying to load PYD directly: {pyd_path}")
    try:
        dll = ctypes.CDLL(pyd_path)
        print("PYD loaded successfully via ctypes!")
    except Exception as ex:
        print(f"ctypes failed: {ex}")
