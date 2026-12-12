"""Baut auf der gemieteten Maschine aus der Kontovariablen RENDER_DEPLOY_SEED (base64, 32 Bytes) die Schluesseldatei fuer den
Push zu GitHub. Gibt nichts vom Schluessel aus. Aufruf: python3 vast-schluessel.py ZIELDATEI"""
import base64, os, sys
from cryptography.hazmat.primitives import serialization as s
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
seed = os.environ.get("RENDER_DEPLOY_SEED", "")
if not seed: sys.exit("RENDER_DEPLOY_SEED fehlt")
k = Ed25519PrivateKey.from_private_bytes(base64.b64decode(seed))
fd = os.open(sys.argv[1], os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
os.write(fd, k.private_bytes(s.Encoding.PEM, s.PrivateFormat.OpenSSH, s.NoEncryption())); os.close(fd)
print("Schluesseldatei geschrieben")
