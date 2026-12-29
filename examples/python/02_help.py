"""b4n1-boost example 2: help."""
import subprocess
BIN = "/home/b4n1/B4N1-Frameworks/private-repos/b4n1-boost/target/release/b4n1-boost"
r = subprocess.run([BIN, "--help"], capture_output=True, text=True)
print("help lines:", len((r.stdout or r.stderr).splitlines()))
print("OK")
