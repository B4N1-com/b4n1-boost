"""b4n1-boost example 3: status."""
import subprocess
BIN = "/home/b4n1/B4N1-Frameworks/private-repos/b4n1-boost/target/release/b4n1-boost"
r = subprocess.run([BIN, "status"], capture_output=True, text=True)
print("status:", (r.stdout or r.stderr).strip()[:120])
print("OK")
