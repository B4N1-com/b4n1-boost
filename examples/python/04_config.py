"""b4n1-boost example 4: config."""
import subprocess
BIN = "/home/b4n1/B4N1-Frameworks/private-repos/b4n1-boost/target/release/b4n1-boost"
r = subprocess.run([BIN, "config"], capture_output=True, text=True)
print("config lines:", len((r.stdout or r.stderr).splitlines()))
print("OK")
