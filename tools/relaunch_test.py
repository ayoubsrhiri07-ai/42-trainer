"""Verifie qu'un serveur d'une ancienne version est remplace au relancement. Usage : python tools/relaunch_test.py"""
import os
import subprocess
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
env = dict(os.environ, TRAINER_PORT="4291", TRAINER_DATA=tempfile.mkdtemp())
os.environ.update(env)
old = subprocess.Popen([sys.executable, "server.py", "--no-open"], cwd=ROOT, env=env,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(4)
import server  # noqa: E402

assert server.bind()[0] is None, "meme version : le serveur lance doit etre garde"
os.utime(os.path.join(ROOT, "web", "program.js"))     # simule une mise a jour du code
httpd, port = server.bind()
assert httpd and port == 4291, "version differente : le vieux serveur doit etre remplace"
assert old.wait(5) is not None
httpd.server_close()
print("RESULTAT : tout est bon")
