# Investor area (/investors/)

`investors/index.html` is an encrypted copy of the investor view of the private
Morcos Investor Portal (claude.ai artifact 583f7a0e-6db9-4578-9eba-ec3d252a1a79).
Nothing readable is stored here: the page is AES-GCM encrypted with a key derived
from the investor password (PBKDF2-SHA256, 310,000 iterations).

Rebuild after any change:
1. Take the portal's index.html, make the investor-only copy (no role switcher,
   no editing, db = seed(), buyer names as initials, no OneDrive links).
2. `python3 tools/encrypt_page.py investor.html investors/index.html "<password>"`
3. Commit and push. Never commit the unencrypted investor.html or the password.

Changing the password = re-run step 2 with a new password. Old remembered devices
are logged out automatically.
