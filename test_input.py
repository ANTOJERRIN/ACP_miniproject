"""Exercise the compiled editor through its normal terminal entry point."""
import subprocess
import sys

for value in ["4294967302", "184467440737095516160", "-4294967290"]:
    result = subprocess.run([sys.argv[1]], input=value + "\n6\n",
                            text=True, capture_output=True, timeout=5, check=True)
    assert "Value out of range" in result.stdout, result.stdout
    assert "Exiting application" in result.stdout
print("Oversized integer inputs rejected and normal exit preserved.")
