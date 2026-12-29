"""b4n1-boost example 6: docs list."""
import subprocess
BIN = "/home/b4n1/B4N1-Frameworks/private-repos/b4n1-boost/target/release/b4n1-boost"
r = subprocess.run([BIN, "docs", "--list"], capture_output=True, text=True)
print("docs:", (r.stdout or r.stderr).strip()[:120])
print("OK")
