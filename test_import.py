import traceback
import sys

print("Python version:", sys.version)
print("Python executable:", sys.executable)
print()

try:
    print("Attempting to import viennals...")
    import viennals as ls
    print("Success!")
except Exception as e:
    print("Error importing viennals:")
    traceback.print_exc()
    print()
    print("Error message:", str(e))
