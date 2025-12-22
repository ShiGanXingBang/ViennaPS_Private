import os
import sys

# Try to use ctypes to load the PYD file and see what dependencies are missing
import ctypes
from ctypes.util import find_library

pyd_path = r"E:\Users\anaconda3\Lib\site-packages\viennals\_core.cp312-win_amd64.pyd"

print(f"Attempting to load: {pyd_path}")
print(f"File exists: {os.path.exists(pyd_path)}")
print(f"File size: {os.path.getsize(pyd_path)} bytes")
print()

# Try to load the DLL
try:
    dll = ctypes.CDLL(pyd_path)
    print("Successfully loaded the DLL!")
except OSError as e:
    print(f"Failed to load DLL: {e}")
    print()
    
# Try to check if common libraries are available
common_libs = ['msvcrt', 'vccorlib140', 'msvcp140', 'vcruntime140']
print("\nChecking for common Visual C++ runtime libraries:")
for lib in common_libs:
    found = find_library(lib)
    print(f"  {lib}: {found}")

# Check Python path
print(f"\nPython path:")
for p in sys.path:
    print(f"  {p}")
