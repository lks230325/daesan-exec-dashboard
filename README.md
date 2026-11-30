# Executive BI Portal

Encrypted static executive reporting portal (`PBKDF2-HMAC-SHA256` + `AES-256-GCM`) for PC, Android, and iOS.

- **Security**: All report payloads are encrypted at rest with `AES-256-GCM` (`600,000` PBKDF2 iterations) and decrypted client-side via WebCrypto only after authorized PIN verification.
- **Privacy**: Search engine indexing (`Googlebot`, `Yeti`, `NaverBot`, `Daumoa`, `Bingbot`) is disabled via `robots.txt` and `noindex, nofollow` directives.
- **Build**: `python build_pages_site.py` outputs static assets to `./dist`.
