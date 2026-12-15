"""Encrypt an HTML page into a password-gated shell (AES-GCM, PBKDF2-SHA256)."""
import sys, os, base64, json
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
src, out, pw = sys.argv[1], sys.argv[2], sys.argv[3]
ITER = 310000
salt, iv = os.urandom(16), os.urandom(12)
key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=ITER).derive(pw.encode())
ct = AESGCM(key).encrypt(iv, open(src, 'rb').read(), None)
blob = json.dumps({"s": base64.b64encode(salt).decode(), "i": base64.b64encode(iv).decode(), "n": ITER, "c": base64.b64encode(ct).decode()})
shell = open(os.path.join(os.path.dirname(__file__), 'shell.html'), encoding='utf-8').read()
open(out, 'w', encoding='utf-8').write(shell.replace('__BLOB__', blob))
print(out, len(blob))
