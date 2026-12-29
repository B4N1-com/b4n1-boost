"""b4n1-boost example 9: license status."""
import subprocess
BIN = "/home/b4n1/B4N1-Frameworks/private-repos/b4n1-boost/target/release/b4n1-boost"
r = subprocess.run([BIN, "license", "status"], capture_output=True, text=True)
print("license:", (r.stdout or r.stderr).strip()[:120])
print("OK")
