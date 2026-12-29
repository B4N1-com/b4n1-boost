"""b4n1-boost example 8: bench."""
import subprocess
BIN = "/home/b4n1/B4N1-Frameworks/private-repos/b4n1-boost/target/release/b4n1-boost"
r = subprocess.run([BIN, "bench", "-i", "100"], capture_output=True, text=True, timeout=120)
print("bench:", (r.stdout or r.stderr).strip()[:120])
print("OK")
