"""b4n1-boost example 10: bad arg returns non-zero."""
import subprocess
BIN = "/home/b4n1/B4N1-Frameworks/private-repos/b4n1-boost/target/release/b4n1-boost"
r = subprocess.run([BIN, "nonexistent-verb-xyz"], capture_output=True, text=True)
print("exit (expect !=0):", r.returncode)
assert r.returncode != 0
print("OK")
